from alembic.migration import MigrationContext
from alembic.autogenerate import compare_metadata

from database.base import Base
from database.connection import engine

from database.models import (
    activity_intervals,
    browser_profiles,
    categories,
    index_jobs,
    pages,
    search_documents,
    setting,
    visits,
    wellbeing_goals,
)

with engine.connect() as connection:

    context = MigrationContext.configure(
        connection,
        opts={"compare_type": True}
    )

    differences = compare_metadata(
        context,
        Base.metadata
    )

    if not differences:
        print("Database schema matches!")
    else:
        print("Schema differences detected:")

        for difference in differences:
            print(difference)