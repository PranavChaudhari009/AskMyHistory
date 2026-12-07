from sqlalchemy import text
from database.connection import engine

with engine.begin() as connection:
    connection.execute(
        text("""
            ALTER TABLE activity_intervals
            RENAME COLUMN crrated_at TO created_at
        """)
    )

    print("Column renamed successfully!")