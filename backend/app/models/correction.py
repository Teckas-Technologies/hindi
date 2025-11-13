from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid
from app.database import Base


class Correction(Base):
    __tablename__ = "corrections"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    error_type = Column(String, nullable=False)  # grammar, spelling, style
    original_text = Column(String, nullable=False)
    corrected_text = Column(String, nullable=False)
    accepted = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    def to_dict(self):
        return {
            "id": str(self.id),
            "userId": str(self.user_id),
            "errorType": self.error_type,
            "originalText": self.original_text,
            "correctedText": self.corrected_text,
            "accepted": self.accepted,
            "createdAt": self.created_at.isoformat() if self.created_at else None,
        }
