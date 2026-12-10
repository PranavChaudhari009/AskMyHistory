from datetime import datetime, timezone
from uuid import uuid4

from database.connection import SessionLocal
from database.models.pages import Pages
from repositories.page_repository import page_repository


with SessionLocal() as db:

    try:

        now = datetime.now(timezone.utc).replace(
            tzinfo=None
        )

        page = Pages(
            url=f"https://example.com/test-{uuid4()}",
            title="Python FastAPI Tutorial",
            domain="example.com",
            first_seen_at=now,
            last_seen_at=now
        )

        # Create page
        result = page_repository.create(db, page)

        print("Created ID:", result.id)

        # Get by ID
        print(
            "Get by ID:",
            page_repository.get_by_id(
                db, result.id
            ).title
        )

        # Get by URL
        print(
            "Get by URL:",
            page_repository.get_by_url(
                db, result.url
            ).url
        )

        # Get by title
        print(
            "Get by title:",
            len(page_repository.get_by_title(
                db, "Python FastAPI Tutorial"
            ))
        )

        # Search by title
        print(
            "Search results:",
            len(page_repository.search_by_title(
                db, "FastAPI"
            ))
        )

        # Get by domain
        print(
            "Domain pages:",
            len(page_repository.get_by_domain(
                db, "example.com"
            ))
        )

        # Count pages
        print(
            "Total pages:",
            page_repository.count(db)
        )

        # Update title
        page_repository.update_title(
            db,
            result,
            "Updated FastAPI Tutorial"
        )

        db.flush()

        print("Updated title:", result.title)

        print("Smoke test completed successfully!")

    except Exception as e:

        print("Repository test failed:", e)
        raise

    finally:

        db.rollback()