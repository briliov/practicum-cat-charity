"""CRUD operations for the Donation model."""

from app.crud.base import CRUDInvestmentsBase
from app.models.donation import Donation


class CRUDDonation(CRUDInvestmentsBase[Donation]):
    """CRUD operations for the Donation model."""


donation_crud: CRUDDonation = CRUDDonation(Donation)
