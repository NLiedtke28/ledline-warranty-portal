from app.models.user import User
from app.core.roles import (
    ROLE_SUPER_ADMIN,
    ROLE_INTERNAL_ADMIN,
    ROLE_INTERNAL_STAFF,
    ROLE_INTERNAL_SUPPORT,
    ROLE_AUDITOR,
    ROLE_CLIENT_ADMIN,
    ROLE_CLIENT_MANAGER,
    ROLE_CLIENT_USER,
    ROLE_CLIENT_VIEWER,
)


def ensure_user_active(user: User) -> None:
    if not user.is_active:
        raise PermissionError("User account is inactive.")


# ------------------------------------------------
# INSTALLATIONS
# ------------------------------------------------

def can_create_installation(user: User) -> None:
    ensure_user_active(user)

    if user.role in {
        ROLE_SUPER_ADMIN,
        ROLE_INTERNAL_ADMIN,
        ROLE_INTERNAL_STAFF,
    }:
        return

    raise PermissionError("User is not allowed to create installations.")


# ------------------------------------------------
# WARRANTY EXTENSIONS
# ------------------------------------------------

def can_extend_warranty(user: User) -> None:
    ensure_user_active(user)

    if user.role in {
        ROLE_SUPER_ADMIN,
        ROLE_INTERNAL_ADMIN,
        ROLE_INTERNAL_STAFF,
    }:
        return

    raise PermissionError("User is not allowed to extend warranties.")


# ------------------------------------------------
# VIEW DATA
# ------------------------------------------------

def can_view_data(user: User) -> None:
    ensure_user_active(user)

    if user.role in {
        ROLE_SUPER_ADMIN,
        ROLE_INTERNAL_ADMIN,
        ROLE_INTERNAL_STAFF,
        ROLE_INTERNAL_SUPPORT,
        ROLE_AUDITOR,
        ROLE_CLIENT_ADMIN,
        ROLE_CLIENT_MANAGER,
        ROLE_CLIENT_USER,
        ROLE_CLIENT_VIEWER,
    }:
        return

    raise PermissionError("User is not allowed to view data.")


# ------------------------------------------------
# CLIENT USER MANAGEMENT
# ------------------------------------------------

def can_manage_client_users(user: User) -> None:
    ensure_user_active(user)

    if user.role in {
        ROLE_SUPER_ADMIN,
        ROLE_INTERNAL_ADMIN,
        ROLE_CLIENT_ADMIN,
    }:
        return

    raise PermissionError("User is not allowed to manage client users.")

def validate_client_invite_role(user: User, role: str) -> None:
    """
    Ensure client admins can only invite valid client roles.
    """

    allowed_roles = {
        ROLE_CLIENT_ADMIN,
        ROLE_CLIENT_MANAGER,
        ROLE_CLIENT_USER,
        ROLE_CLIENT_VIEWER,
    }

    if user.role == ROLE_CLIENT_ADMIN:
        if role not in allowed_roles:
            raise PermissionError("Invalid role for client invitation.")