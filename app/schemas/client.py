from pydantic import BaseModel
from datetime import datetime


# ------------------------------------------------
# BASE
# ------------------------------------------------

class ClientBase(BaseModel):
    name: str


# ------------------------------------------------
# CREATE
# ------------------------------------------------

class ClientCreate(ClientBase):
    pass


# ------------------------------------------------
# RESPONSE
# ------------------------------------------------

class ClientResponse(ClientBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True