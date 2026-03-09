from datetime import date
from dateutil.relativedelta import relativedelta
from sqlalchemy.orm import Session

from app.models.installation import InstalledProduct
from app.models.product import ProductMaster
from app.models.job import Job
from app.models.warranty import WarrantyExtension


def create_installed_products_from_quantity(
    db: Session,
    *,
    job_id: int,
    product_master_id: int,
    quantity: int,
    installation_date: date,
) -> list[InstalledProduct]:
    """
    Explodes a quantity-based installation into per-unit InstalledProduct rows.
    Snapshots warranty duration and computes expiry date.
    Enforces immutability rules (no additions to completed jobs).
    """

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")

    job = db.get(Job, job_id)
    if not job:
        raise ValueError("Job not found.")

    if job.status == "COMPLETED":
        raise ValueError("Cannot add installations to a completed job.")

    product = db.get(ProductMaster, product_master_id)
    if not product:
        raise ValueError("ProductMaster not found.")

    warranty_months = product.default_warranty_months
    expiry_date = installation_date + relativedelta(months=warranty_months)

    installed_units: list[InstalledProduct] = []

    with db.begin():
        for _ in range(quantity):
            unit = InstalledProduct(
                job_id=job_id,
                product_master_id=product_master_id,
                installation_date=installation_date,
                warranty_duration_months=warranty_months,
                warranty_expiry_date=expiry_date,
            )
            db.add(unit)
            installed_units.append(unit)

    for unit in installed_units:
        db.refresh(unit)

    return installed_units


def extend_warranty(
    db: Session,
    *,
    installed_product_id: int,
    extension_months: int,
    reason: str | None,
    performed_by_user_id: int,
) -> None:
    """
    Extends warranty for a single InstalledProduct.
    Creates WarrantyExtension record and updates authoritative expiry.
    """

    if extension_months <= 0:
        raise ValueError("Extension months must be greater than zero.")

    product = db.get(InstalledProduct, installed_product_id)
    if not product:
        raise ValueError("InstalledProduct not found.")

    previous_expiry = product.warranty_expiry_date
    new_expiry = previous_expiry + relativedelta(months=extension_months)

    with db.begin():
        extension = WarrantyExtension(
            installed_product_id=installed_product_id,
            extension_months=extension_months,
            previous_expiry_date=previous_expiry,
            new_expiry_date=new_expiry,
            reason=reason,
            created_by_user_id=performed_by_user_id,
        )

        product.warranty_expiry_date = new_expiry

        db.add(extension)

    db.refresh(product)