from fastapi import APIRouter, Depends
from app.schemas import TransliterationRequest, TransliterationResponse
from app.services.transliterator import transliterator
from app.services.auth import get_current_user
from app.models.user import User

router = APIRouter(prefix="/api", tags=["Transliteration"])


@router.post("/transliterate", response_model=dict)
async def transliterate_text(
    request: TransliterationRequest,
    current_user: User = Depends(get_current_user)
):
    """
    Transliterate Hinglish (Roman script) to Hindi (Devanagari)

    Requires authentication.
    """
    result = transliterator.transliterate(request.text)

    return {
        "success": True,
        "data": result
    }
