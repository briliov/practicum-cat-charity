"""API endpoints for managing Donations."""

from fastapi import APIRouter

from app.api.dependencies import SessionDep
from app.crud import charity_project_crud, donation_crud
from app.models.donation import Donation
from app.schemas import DonationCreate, DonationDB, DonationFullInfoDB
from app.services.investments import invest_funds

router = APIRouter()


@router.get(
    '/',
    response_model=list[DonationFullInfoDB],
    response_model_exclude_none=True,
    summary='Get All Donations',
    description='Показать список всех пожертвований.',
)
async def get_all_donations(
    session: SessionDep,
) -> list[Donation]:
    """Return a list of all existing donations."""
    return await donation_crud.get_multi(session=session)


@router.post(
    '/',
    response_model=DonationDB,
    response_model_exclude_none=True,
    summary='Create Donation',
    description='Создать пожертвование.',
)
async def create_new_donation(
    donation: DonationCreate,
    session: SessionDep,
) -> Donation:
    """Create a new donation."""
    new_donation = await donation_crud.create(
        obj_in_data=donation.model_dump(),
        session=session,
    )
    open_projects = await charity_project_crud.get_not_fully_invested_items(
        session=session
    )
    modified_entities = invest_funds(
        projects=open_projects,
        donations=[new_donation],
    )
    session.add_all(modified_entities)
    await session.commit()
    await session.refresh(new_donation)
    return new_donation
