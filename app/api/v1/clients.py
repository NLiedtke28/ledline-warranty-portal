from fastapi import APIRouter, HTTPException
from sqlalchemy import select

from app.api.dependencies import DBSession, CurrentUser
from app.models.client import Client
from app.services.access_service import can_view_data
from app.schemas.client import ClientCreate, ClientResponse


router = APIRouter(prefix="/clients", tags=["clients"])


# ------------------------------------------------
# CREATE CLIENT
# ------------------------------------------------

@router.post("/", response_model=ClientResponse)
def create_client(
    client: ClientCreate,
    db: DBSession,
    user: CurrentUser,
):
    new_client = Client(name=client.name)

    db.add(new_client)
    db.commit()
    db.refresh(new_client)

    return new_client


# ------------------------------------------------
# LIST CLIENTS
# ------------------------------------------------

@router.get("/", response_model=list[ClientResponse])
def list_clients(
    db: DBSession,
    user: CurrentUser,
):
    can_view_data(user)

    stmt = select(Client)
    result = db.execute(stmt)

    return result.scalars().all()


# ------------------------------------------------
# GET CLIENT
# ------------------------------------------------

@router.get("/{client_id}", response_model=ClientResponse)
def get_client(
    client_id: int,
    db: DBSession,
    user: CurrentUser,
):
    can_view_data(user)

    client = db.get(Client, client_id)

    if not client:
        raise HTTPException(status_code=404, detail="Client not found")

    return client