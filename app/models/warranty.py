from sqlalchemy import Integer, ForeignKey, Date, DateTime, String, Index
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime

from app.db import Base


class WarrantyExtension(Base):
    __tablename__ = "warranty_extensions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    installed_product_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("installed_products.id"),
        nullable=False,
        index=True,
    )

    extension_months: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    previous_expiry_date: Mapped[datetime.date] = mapped_column(
        Date,
        nullable=False,
    )

    new_expiry_date: Mapped[datetime.date] = mapped_column(
        Date,
        nullable=False,
    )

    reason: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    created_by_user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
        index=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    __table_args__ = (
        Index(
            "ix_warranty_extensions_product_created",
            "installed_product_id",
            "created_at",
        ),
    )