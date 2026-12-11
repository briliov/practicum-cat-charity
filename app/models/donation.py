"""SQLAlchemy model for donation."""

from sqlalchemy import ForeignKey, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import InvestmentBase


class Donation(InvestmentBase):
    """Database model representing a donation."""

    comment: Mapped[str | None] = mapped_column(Text)
    user_id: Mapped[int | None] = mapped_column(
        Integer,
        ForeignKey('user.id'),
        nullable=True,
    )

    def __repr__(self) -> str:
        """Return a human-readable string representation of the donation."""
        return f'Donnation with comment {self.comment}'
