from sqlalchemy import text, inspect
from database.connection import engine


def test_database_tables():

    expected_tables = {
        "browser_profiles",
        "categories",
        "pages",
        "visits",
        "activity_intervals",
        "search_documents",
        "index_jobs",
        "settings",
        "wellbeing_goals"
    }

    actual_tables = set(
        inspect(engine).get_table_names()
    )

    assert expected_tables == actual_tables


def test_foreign_keys():

    with engine.connect() as conn:
        result = conn.execute(
            text("PRAGMA foreign_keys")
        ).scalar()

        assert result == 1


def test_wal_mode():

    with engine.connect() as conn:
        result = conn.execute(
            text("PRAGMA journal_mode")
        ).scalar()

        assert result == "wal"


def test_busy_timeout():

    with engine.connect() as conn:
        result = conn.execute(
            text("PRAGMA busy_timeout")
        ).scalar()

        assert result == 5000