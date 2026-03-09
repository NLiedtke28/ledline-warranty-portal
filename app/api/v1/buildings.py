from fastapi import APIRouter, HTTPException
from sqlalchemy import select

from app.api.dependencies import DBSession, CurrentUser
from app.models.building import Building
from app.schemas.building import BuildingCreate, BuildingResponse
from app.services.access_service import can_view_data


router = APIRouter(prefix="/buildings", tags=["buildings"])


# ------------------------------------------------
# CREATE BUILDING
# ------------------------------------------------

@router.post("/", response_model=BuildingResponse)
def create_building(
    building: BuildingCreate,
    db: DBSession,
    user: CurrentUser,
):
    new_building = Building(
        name=building.name,
        client_id=building.client_id,
    )

    db.add(new_building)
    db.commit()
    db.refresh(new_building)

    return new_building


# ------------------------------------------------
# LIST BUILDINGS
# ------------------------------------------------

@router.get("/", response_model=list[BuildingResponse])
def list_buildings(
    db: DBSession,
    user: CurrentUser,
):
    can_view_data(user)

    stmt = select(Building)
    result = db.execute(stmt)

    return result.scalars().all()


# ------------------------------------------------
# GET BUILDING
# ------------------------------------------------

@router.get("/{building_id}", response_model=BuildingResponse)
def get_building(
    building_id: int,
    db: DBSession,
    user: CurrentUser,
):
    can_view_data(user)

    building = db.get(Building, building_id)

    if not building:
        raise HTTPException(status_code=404, detail="Building not found")

    return building