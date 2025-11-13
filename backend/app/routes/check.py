from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import GrammarCheckRequest, GrammarCheckResponse
from app.services.grammar_checker import grammar_checker
from app.services.auth import get_current_user
from app.models.user import User

router = APIRouter(prefix="/api/check", tags=["Grammar Checking"])


@router.post("/grammar", response_model=dict)
async def check_grammar(
    request: GrammarCheckRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Check text for grammar, spelling, and style errors

    Requires authentication. Updates user's word usage count.
    """
    # Check usage limits
    word_count = len(request.text.split())

    # Free tier limit: 500 words/month
    if current_user.subscription_tier.value == "free":
        if current_user.words_used_this_month + word_count > 500:
            raise HTTPException(
                status_code=403,
                detail="Monthly word limit exceeded. Please upgrade to Pro or Premium."
            )

    # Check the text
    result = grammar_checker.check_text(request.text)

    # Update user's word count
    current_user.words_used_this_month += word_count
    db.commit()

    return {
        "success": True,
        "data": result
    }


@router.get("/stats")
async def get_stats(current_user: User = Depends(get_current_user)):
    """Get user's usage statistics"""
    limit = 500 if current_user.subscription_tier.value == "free" else None

    return {
        "success": True,
        "data": {
            "wordsUsed": current_user.words_used_this_month,
            "wordsLimit": limit,
            "tier": current_user.subscription_tier.value
        }
    }
