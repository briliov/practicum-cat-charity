"""SQLAlchemy model for donation."""

from sqlalchemy import Text
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import InvestmentBase


class Donation(InvestmentBase):
    """Database model representing a donation."""

    comment: Mapped[str | None] = mapped_column(Text)

    def __repr__(self) -> str:
        """Return a human-readable string representation of the donation."""
        return f'Donnation with comment {self.comment}'
