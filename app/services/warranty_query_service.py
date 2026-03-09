from datetime import date, timedelta
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.installation import InstalledProduct
from app.config import settings


def get_installed_products_by_status(
    db: Session,
    *,
    status: str,
    limit: int = 100,
    offset: int = 0,
) -> list[InstalledProduct]:
    """
    Retrieves InstalledProduct records filtered by computed warranty status.
    Filtering happens at the database level using expiry date.
    """

    today = date.today()
    threshold_date = today + timedelta(
        days=settings.WARRANTY_EXPIRING_SOON_DAYS
    )

    stmt = select(InstalledProduct)

    if status == "EXPIRED":
        stmt = stmt.where(InstalledProduct.warranty_expiry_date < today)

    elif status == "EXPIRING_SOON":
        stmt = stmt.where(
            InstalledProduct.warranty_expiry_date >= today,
            InstalledProduct.warranty_expiry_date <= threshold_date,
        )

    elif status == "ACTIVE":
        stmt = stmt.where(
            InstalledProduct.warranty_expiry_date > threshold_date
        )

    else:
        raise ValueError("Invalid warranty status filter.")

    stmt = stmt.limit(limit).offset(offset)

    result = db.execute(stmt)
    return result.scalars().all()