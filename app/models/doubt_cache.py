"""PostgreSQL-backed cache for AI-generated MCQ doubt explanations."""

from datetime import datetime, timezone

from sqlalchemy import DateTime, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class McqExplanationCache(Base):
    """Stores a Gemini explanation once per (question_hash, selected_option) and serves it free forever."""

    __tablename__ = "mcq_explanation_cache"
    __table_args__ = (
        UniqueConstraint("question_hash", "selected_option", name="uq_mcq_question_option_cache"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    question_hash: Mapped[str] = mapped_column(String(64), index=True, nullable=False)
    selected_option: Mapped[str] = mapped_column(String(4), nullable=False)
    correct_option: Mapped[str] = mapped_column(String(4), nullable=False)
    question_text: Mapped[str] = mapped_column(Text, nullable=False)
    explanation_text: Mapped[str] = mapped_column(Text, nullable=False)
    source: Mapped[str] = mapped_column(String(32), nullable=False, default="gemini")
    hit_count: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )
