from datetime import date
from app.config import settings


STATUS_ACTIVE = "ACTIVE"
STATUS_EXPIRING_SOON = "EXPIRING_SOON"
STATUS_EXPIRED = "EXPIRED"


def compute_warranty_status(expiry_date: date) -> str:
    """
    Computes warranty status from expiry date.
    Does not mutate state.
    Pure deterministic function.
    """

    today = date.today()

    if expiry_date < today:
        return STATUS_EXPIRED

    days_remaining = (expiry_date - today).days

    if days_remaining <= settings.WARRANTY_EXPIRING_SOON_DAYS:
        return STATUS_EXPIRING_SOON

    return STATUS_ACTIVE