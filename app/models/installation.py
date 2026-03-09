from sqlalchemy import Integer, ForeignKey, Date, DateTime, Index
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime

from app.db import Base


class InstalledProduct(Base):
    __tablename__ = "installed_products"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    job_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("jobs.id"),
        nullable=False,
        index=True,
    )

    product_master_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("product_master.id"),
        nullable=False,
        index=True,
    )

    installation_date: Mapped[datetime.date] = mapped_column(
        Date,
        nullable=False,
        index=True,
    )

    warranty_duration_months: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    warranty_expiry_date: Mapped[datetime.date] = mapped_column(
        Date,
        nullable=False,
        index=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False,
    )

    __table_args__ = (
        Index("ix_installed_products_job_product", "job_id", "product_master_id"),
        Index("ix_installed_products_expiry", "warranty_expiry_date"),
    )