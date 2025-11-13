from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.user import User
from app.models.document import Document
from app.schemas import DocumentCreate, DocumentUpdate, DocumentResponse
from app.services.auth import get_current_user

router = APIRouter(prefix="/api/documents", tags=["Documents"])


@router.get("", response_model=dict)
async def list_documents(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all documents for current user"""
    documents = db.query(Document).filter(
        Document.user_id == current_user.id
    ).order_by(Document.updated_at.desc()).all()

    return {
        "success": True,
        "data": [doc.to_dict() for doc in documents]
    }


@router.get("/{document_id}", response_model=dict)
async def get_document(
    document_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get a specific document"""
    document = db.query(Document).filter(
        Document.id == document_id,
        Document.user_id == current_user.id
    ).first()

    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )

    return {
        "success": True,
        "data": document.to_dict()
    }


@router.post("", response_model=dict)
async def create_document(
    doc_data: DocumentCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new document"""
    word_count = len(doc_data.content.split())

    document = Document(
        user_id=current_user.id,
        title=doc_data.title,
        content=doc_data.content,
        word_count=word_count
    )

    db.add(document)
    db.commit()
    db.refresh(document)

    return {
        "success": True,
        "data": document.to_dict(),
        "message": "Document created successfully"
    }


@router.put("/{document_id}", response_model=dict)
async def update_document(
    document_id: str,
    doc_data: DocumentUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update a document"""
    document = db.query(Document).filter(
        Document.id == document_id,
        Document.user_id == current_user.id
    ).first()

    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )

    if doc_data.title is not None:
        document.title = doc_data.title
    if doc_data.content is not None:
        document.content = doc_data.content
        document.word_count = len(doc_data.content.split())

    db.commit()
    db.refresh(document)

    return {
        "success": True,
        "data": document.to_dict(),
        "message": "Document updated successfully"
    }


@router.delete("/{document_id}", response_model=dict)
async def delete_document(
    document_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a document"""
    document = db.query(Document).filter(
        Document.id == document_id,
        Document.user_id == current_user.id
    ).first()

    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )

    db.delete(document)
    db.commit()

    return {
        "success": True,
        "message": "Document deleted successfully"
    }
