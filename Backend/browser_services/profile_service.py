from datetime import datetime, timezone

from sqlalchemy.orm import Session

from repositories.profile_repository import profile_repository


class ProfileService:

    def __init__(self, db: Session):
        self.db = db
        self.profile_repository = profile_repository


    def register_profile(self, profile_path: str, **profile_data):

        if not profile_path.strip():
            raise ValueError("Profile path cannot be empty")

        existing_profile = self.profile_repository.get_by_path(
            self.db,
            profile_path
        )

        if existing_profile:
            return existing_profile

        ProfileModel = self.profile_repository.model

        profile = ProfileModel(
            profile_path=profile_path,
            is_connected=True,
            **profile_data
        )

        try:

            profile = self.profile_repository.create(
                self.db,
                profile
            )

            self.db.commit()
            self.db.refresh(profile)

            return profile

        except Exception:

            self.db.rollback()
            raise


    def get_profile(self, profile_id: int):

        profile = self.profile_repository.get_by_id(
            self.db,
            profile_id
        )

        if profile is None:
            raise ValueError("Browser profile not found")

        return profile


    def get_connected_profiles(self):

        return self.profile_repository.get_connected(
            self.db
        )


    def connect_profile(self, profile_id: int):

        return self._set_connection(profile_id, True)


    def disconnect_profile(self, profile_id: int):

        return self._set_connection(profile_id, False)


    def _set_connection(self, profile_id: int, connected: bool):

        profile = self.get_profile(profile_id)

        try:

            profile = self.profile_repository.set_connected(
                self.db,
                profile,
                connected
            )

            self.db.commit()

            return profile

        except Exception:

            self.db.rollback()
            raise


    def update_last_synced(self, profile_id: int):

        profile = self.get_profile(profile_id)

        synced_at = datetime.now(timezone.utc).replace(
            tzinfo=None
        )

        try:

            profile = self.profile_repository.update_last_synced(
                self.db,
                profile,
                synced_at
            )

            self.db.commit()

            return profile

        except Exception:

            self.db.rollback()
            raise