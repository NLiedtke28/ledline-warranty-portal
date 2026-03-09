from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.auth.dependencies import get_current_user
from app.models.user import User


# Database session shortcut
DBSession = Annotated[Session, Depends(get_db)]


# Current authenticated user
CurrentUser = Annotated[User, Depends(get_current_user)]