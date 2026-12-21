import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import CheckConstraint, DateTime, UniqueConstraint
from sqlmodel import Field, SQLModel

from backend.app.modules.stores.models import utc_now


class Product(SQLModel, table=True):
    __tablename__ = "products"
    __table_args__ = (
        UniqueConstraint("store_id", "external_id"),
        CheckConstraint("price >= 0", name="price_not_negative"),
        CheckConstraint("stock_quantity >= 0", name="stock_not_negative"),
    )

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    store_id: uuid.UUID = Field(foreign_key="stores.id", index=True, ondelete="CASCADE")
    external_id: str = Field(max_length=255)
    name: str = Field(max_length=500)
    description: str = ""
    category: str | None = Field(default=None, max_length=200, index=True)
    price: Decimal = Field(max_digits=10, decimal_places=2)
    currency: str = Field(default="EUR", max_length=3)
    stock_quantity: int = 0
    created_at: datetime = Field(
        default_factory=utc_now, sa_type=DateTime(timezone=True)
    )
    updated_at: datetime = Field(
        default_factory=utc_now,
        sa_type=DateTime(timezone=True),
        sa_column_kwargs={"onupdate": utc_now},
    )
