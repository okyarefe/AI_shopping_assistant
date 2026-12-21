from collections.abc import Iterator

from fastapi.testclient import TestClient
from sqlmodel import Session, create_engine

from backend.app.infrastructure.database import get_session
from backend.app.main import app


def test_health_reports_ok_when_database_is_reachable(client: TestClient) -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok"}


def test_health_returns_503_when_database_is_unreachable() -> None:
    # Nothing listens on port 1, so the connection is refused.
    unreachable = create_engine(
        "postgresql+psycopg://shop:shop@127.0.0.1:1/shop",
        connect_args={"connect_timeout": 1},
    )

    def unreachable_session() -> Iterator[Session]:
        with Session(unreachable) as session:
            yield session

    app.dependency_overrides[get_session] = unreachable_session
    try:
        response = TestClient(app).get("/health")
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 503
    assert response.json() == {"status": "error", "database": "unreachable"}
