
from datetime import datetime, timezone
from sqlalchemy.orm import Session

from repositories.visit_repository import visit_repository
from repositories.profile_repository import profile_repository
from browser_services.page_service import PageService


class VisitService:

    def __init__(self, db: Session):

        self.db = db
        self.visit_repository = visit_repository
        self.profile_repository = profile_repository
        self.page_service = PageService(db)


    def _normalize_datetime(
        self,
        visited_at: datetime | None
    ):

        if visited_at is None:
            visited_at = datetime.now(timezone.utc)

        if visited_at.tzinfo is not None:
            visited_at = visited_at.astimezone(
                timezone.utc
            ).replace(tzinfo=None)

        return visited_at


    def record_visit(
    self,
    profile_id: int,
    url: str,
    title: str | None = None,
    visited_at: datetime | None = None,
    source_visit_id=None,
    source: str = "chrome_history"
):

        try:

            # 1. Validate browser profile

            profile = self.profile_repository.get_by_id(
                self.db,
                profile_id
            )

            if profile is None:
                raise ValueError(
                    f"Browser profile {profile_id} not found"
                )

            # 2. Prevent duplicate visits

            if source_visit_id is not None:

                existing_visit = (
                    self.visit_repository.get_by_source_visit_id(
                        self.db,
                        profile_id,
                        source_visit_id
                    )
                )

                if existing_visit is not None:
                    return existing_visit

            # 3. Normalize timestamp

            visited_at = self._normalize_datetime(
                visited_at
            )

            # 4. Create or update page

            page = self.page_service.create_or_update_page(
                url=url,
                title=title,
                visited_at=visited_at
            )

            # 5. Create visit object

            VisitModel = self.visit_repository.model

            visit = VisitModel(
    profile_id=profile_id,
    page_id=page.id,
    visited_at=visited_at,
            source_visit_id=source_visit_id,
            page_title=title,
               source=source
)

            # 6. Save visit

            visit = self.visit_repository.create(
                self.db,
                visit
            )

            # 7. Commit transaction

            self.db.commit()
            self.db.refresh(visit)

            return visit

        except Exception:

            self.db.rollback()
            raise
