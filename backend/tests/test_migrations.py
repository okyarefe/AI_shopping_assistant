from alembic import command
from alembic.config import Config
from sqlalchemy import inspect, text

from backend.app.infrastructure.database import engine


def test_vector_extension_is_installed() -> None:
    with engine.connect() as connection:
        extension = connection.execute(
            text("SELECT extname FROM pg_extension WHERE extname = 'vector'")
        ).scalar()

    assert extension == "vector"


def test_models_match_migrations(alembic_config: Config) -> None:
    """Fails if a model was changed without generating a migration."""
    command.check(alembic_config)


def test_migrations_can_be_reverted_and_reapplied(alembic_config: Config) -> None:
    command.downgrade(alembic_config, "base")
    assert set(inspect(engine).get_table_names()) == {"alembic_version"}

    command.upgrade(alembic_config, "head")
    assert {"stores", "products"} <= set(inspect(engine).get_table_names())
