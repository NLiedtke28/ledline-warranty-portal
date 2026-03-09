from pydantic import BaseModel
from datetime import datetime


# ------------------------------------------------
# BASE
# ------------------------------------------------

class BuildingBase(BaseModel):
    name: str
    client_id: int


# ------------------------------------------------
# CREATE
# ------------------------------------------------

class BuildingCreate(BuildingBase):
    pass


# ------------------------------------------------
# RESPONSE
# ------------------------------------------------

class BuildingResponse(BuildingBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True