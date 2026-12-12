from datetime import datetime, timezone

from sqlalchemy.orm import Session
from uuid import uuid4

from repositories.activity_repository import activity_repository
from repositories.profile_repository import profile_repository
from repositories.page_repository import page_repository

from browser_services.settings_service import SettingsService


class ActivityService:

    def __init__(self, db: Session):

        self.db = db

        self.activity_repository = activity_repository
        self.profile_repository = profile_repository
        self.page_repository = page_repository

        self.settings_service = SettingsService(db)


    def _normalize_datetime(self, value: datetime):

        if value.tzinfo is not None:
            value = value.astimezone(
                timezone.utc
            ).replace(tzinfo=None)

        return value


    def record_activity(
        self,
        profile_id: int,
        page_id: int,
        started_at: datetime,
        ended_at: datetime
    ):

        # 1. Check whether tracking is enabled

        if not self.settings_service.is_tracking_enabled():
            return None


        # 2. Validate browser profile

        profile = self.profile_repository.get_by_id(
            self.db,
            profile_id
        )

        if profile is None:
            raise ValueError("Browser profile not found")


        # 3. Validate page

        page = self.page_repository.get_by_id(
            self.db,
            page_id
        )

        if page is None:
            raise ValueError("Page not found")


        # 4. Normalize timestamps

        started_at = self._normalize_datetime(started_at)
        ended_at = self._normalize_datetime(ended_at)


        # 5. Validate timestamps

        if ended_at <= started_at:
            raise ValueError(
                "End time must be greater than start time"
            )


        # 6. Calculate duration

        duration_seconds = int(
            (ended_at - started_at).total_seconds()
        )

        if duration_seconds <= 0:
            raise ValueError("Invalid activity duration")


        # 7. Prevent duplicate intervals

        existing_activity = self.activity_repository.find_one(
            self.db,
            profile_id=profile_id,
            page_id=page_id,
            started_at=started_at,
            ended_at=ended_at
        )

        if existing_activity is not None:
            return existing_activity


        # 8. Create activity object

        ActivityModel = self.activity_repository.model

        activity = ActivityModel(
    event_id=str(uuid4()),
    profile_id=profile_id,
    page_id=page_id,
    started_at=started_at,
    ended_at=ended_at,
    active_seconds=duration_seconds
)


        # 9. Save activity

        try:

            activity = self.activity_repository.create(
                self.db,
                activity
            )

            self.db.commit()
            self.db.refresh(activity)

            return activity

        except Exception:

            self.db.rollback()
            raise


    def get_profile_activity(
        self,
        profile_id: int,
        skip: int = 0,
        limit: int = 100
    ):

        return self.activity_repository.get_by_profile_id(
            self.db,
            profile_id,
            skip=skip,
            limit=limit
        )


    def get_page_activity(
        self,
        page_id: int,
        skip: int = 0,
        limit: int = 100
    ):

        return self.activity_repository.get_by_page_id(
            self.db,
            page_id,
            skip=skip,
            limit=limit
        )