import secrets
from datetime import datetime, timedelta
from sqlalchemy.orm import Session

from app.models.user_invite import UserInvite
from app.models.user import User
from app.auth.security import hash_password
from app.config import settings


INVITE_EXPIRATION_HOURS = 48


def generate_invite_token() -> str:
    """
    Generates a secure random token for invitations.
    """
    return secrets.token_urlsafe(32)


def create_invite(
    db: Session,
    *,
    email: str,
    client_id: int,
    role: str,
    invited_by_user_id: int,
) -> UserInvite:

    existing_user = db.query(User).filter(User.email == email).first()

    if existing_user:
        raise ValueError("A user with this email already exists.")

    token = generate_invite_token()

    invite = UserInvite(
        email=email,
        role=role,
        client_id=client_id,
        token=token,
        invited_by_user_id=invited_by_user_id,
        expires_at=datetime.utcnow() + timedelta(hours=INVITE_EXPIRATION_HOURS),
    )

    db.add(invite)
    db.commit()
    db.refresh(invite)

    return invite


def validate_invite_token(
    db: Session,
    *,
    token: str,
) -> UserInvite:

    invite = db.query(UserInvite).filter(UserInvite.token == token).first()

    if not invite:
        raise ValueError("Invalid invitation token.")

    if invite.accepted_at is not None:
        raise ValueError("Invitation already used.")

    if invite.expires_at < datetime.utcnow():
        raise ValueError("Invitation has expired.")

    return invite


def accept_invite(
    db: Session,
    *,
    token: str,
    password: str,
) -> User:

    invite = validate_invite_token(db=db, token=token)

    user = User(
        email=invite.email,
        password_hash=hash_password(password),
        role=invite.role,
        client_id=invite.client_id,
        is_active=True,
    )

    invite.accepted_at = datetime.utcnow()

    db.add(user)
    db.commit()
    db.refresh(user)

    return user