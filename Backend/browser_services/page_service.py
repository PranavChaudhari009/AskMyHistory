
from datetime import datetime, timezone
from urllib.parse import urlparse
from sqlalchemy.orm import Session

from repositories.page_repository import page_repository
from browser_services.category_service import CategoryService
from database.models.pages import Pages


class PageService:

    def __init__(self, db: Session):
        self.db = db
        self.page_repository = page_repository
        self.category_service = CategoryService(db)


    def extract_domain(self, url: str) -> str:

        domain = urlparse(url).hostname

        if not domain:
            raise ValueError("Invalid URL")

        return domain


    def create_or_update_page(
        self,
        url: str,
        title: str | None = None,
        visited_at: datetime | None = None
    ):

        domain = self.extract_domain(url)

        if visited_at is None:
            visited_at = datetime.now(timezone.utc)

        if visited_at.tzinfo is not None:
            visited_at = visited_at.astimezone(
                timezone.utc
            ).replace(tzinfo=None)

        existing_page = self.page_repository.get_by_url(
            self.db,
            url
        )

        # CASE 1: Existing page

        if existing_page is not None:

            update_data = {
                "title": title or existing_page.title,

                "last_seen_at": max(
                    existing_page.last_seen_at,
                    visited_at
                ),

                "first_seen_at": min(
                    existing_page.first_seen_at,
                    visited_at
                ),

                "updated_at": datetime.now(
                    timezone.utc
                ).replace(tzinfo=None)
            }

            if existing_page.categories_id is None:

                category = self.category_service.get_category_for_domain(
                    domain
                )

                update_data["categories_id"] = (
                    category.id if category else None
                )

            return self.page_repository.update(
                self.db,
                existing_page,
                **update_data
            )

        # CASE 2: New page

        category = self.category_service.get_category_for_domain(
            domain
        )

        new_page = Pages(
            url=url,
            title=title,
            domain=domain,
            categories_id=category.id if category else None,
            first_seen_at=visited_at,
            last_seen_at=visited_at
        )

        return self.page_repository.create(
            self.db,
            new_page
        )
