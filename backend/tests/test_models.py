import uuid
from decimal import Decimal

import pytest
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, select

from backend.app.modules.catalog.models import Product
from backend.app.modules.stores.models import Store


@pytest.fixture
def store(session: Session) -> Store:
    store = Store(name="Test Shop")
    session.add(store)
    session.flush()
    return store


def make_product(
    store_id: uuid.UUID, external_id: str = "sku-1", price: str = "99.90"
) -> Product:
    return Product(
        store_id=store_id,
        external_id=external_id,
        name="Insulated ski jacket",
        price=Decimal(price),
    )


def test_saves_product_with_defaults(session: Session, store: Store) -> None:
    session.add(make_product(store.id))
    session.flush()

    saved = session.exec(select(Product)).one()
    assert saved.store_id == store.id
    assert saved.price == Decimal("99.90")
    assert saved.currency == "EUR"
    assert saved.stock_quantity == 0


def test_rejects_duplicate_external_id_in_same_store(
    session: Session, store: Store
) -> None:
    session.add(make_product(store.id))
    session.flush()

    session.add(make_product(store.id))
    with pytest.raises(IntegrityError):
        session.flush()


def test_allows_same_external_id_in_different_stores(
    session: Session, store: Store
) -> None:
    other_store = Store(name="Other Shop")
    session.add(other_store)
    session.flush()

    session.add_all([make_product(store.id), make_product(other_store.id)])
    session.flush()

    assert len(session.exec(select(Product)).all()) == 2


def test_rejects_product_for_unknown_store(session: Session) -> None:
    session.add(make_product(uuid.uuid4()))

    with pytest.raises(IntegrityError):
        session.flush()


def test_rejects_negative_price(session: Session, store: Store) -> None:
    session.add(make_product(store.id, price="-1.00"))

    with pytest.raises(IntegrityError):
        session.flush()


def test_deleting_store_deletes_its_products(session: Session, store: Store) -> None:
    session.add(make_product(store.id))
    session.flush()

    session.delete(store)
    session.flush()
    session.expunge_all()

    assert session.exec(select(Product)).all() == []
