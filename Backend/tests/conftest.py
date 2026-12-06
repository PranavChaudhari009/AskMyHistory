import pytest

from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker

from database.base import Base
from database import models


@pytest.fixture
def db_session(tmp_path):

    db_path = tmp_path / "test.db"

    engine = create_engine(
        f"sqlite:///{db_path.as_posix()}"
    )

    @event.listens_for(engine, "connect")
    def enable_foreign_keys(dbapi_connection, connection_record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys = ON")
        cursor.close()

    Base.metadata.create_all(bind=engine)

    TestingSessionLocal = sessionmaker(bind=engine)

    session = TestingSessionLocal()

    try:
        yield session
    finally:
        session.close()
        engine.dispose()
        