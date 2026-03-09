from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_db
from app.auth.dependencies import get_current_user
from app.models.user import User
from app.services import invite_service
from app.services.access_service import (
    can_manage_client_users,
    validate_client_invite_role,
)


router = APIRouter(prefix="/invites", tags=["invites"])


@router.post("/")
def create_invite(
    email: str,
    role: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    # RBAC check
    can_manage_client_users(current_user)

    validate_client_invite_role(current_user, role)

    if current_user.client_id is None:
        raise HTTPException(status_code=400, detail="User not associated with a client")

    invite = invite_service.create_invite(
        db=db,
        email=email,
        role=role,
        client_id=current_user.client_id,
        invited_by_user_id=current_user.id,
    )

    return {
        "email": invite.email,
        "token": invite.token,
        "expires_at": invite.expires_at,
    }


@router.post("/accept")
def accept_invite(
    token: str,
    password: str,
    db: Session = Depends(get_db),
):
    user = invite_service.accept_invite(
        db=db,
        token=token,
        password=password,
    )

    return {
        "user_id": user.id,
        "email": user.email,
    }