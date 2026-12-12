import json

from sqlalchemy.orm import Session

from repositories.settings_repository import settings_repository


class SettingsService:

    def __init__(self, db: Session):
        self.db = db
        self.settings_repository = settings_repository


    def get_setting(self, key: str, default=None):

        setting = self.settings_repository.get_by_key(
            self.db,
            key
        )

        if setting is None:
            return default

        return json.loads(setting.value)


    def set_setting(self, key: str, value):

        if not key.strip():
            raise ValueError("Setting key cannot be empty")

        encoded_value = json.dumps(value)

        try:

            setting = self.settings_repository.set_value(
                self.db,
                key,
                encoded_value
            )

            self.db.commit()

            return setting

        except Exception:

            self.db.rollback()
            raise


    def get_all_settings(self):

        settings = self.settings_repository.get_all(
            self.db
        )

        return {
            setting.key: json.loads(setting.value)
            for setting in settings
        }


    def is_tracking_enabled(self):

        return self.get_setting(
            "tracking_enabled",
            False
        )


    def is_wellbeing_enabled(self):

        return self.get_setting(
            "wellbeing_enabled",
            True
        )


    def is_auto_sync_enabled(self):

        return self.get_setting(
            "auto_sync_enabled",
            True
        )


    def is_setup_completed(self):

        return self.get_setting(
            "setup_completed",
            False
        )


    def complete_setup(self):

        return self.set_setting(
            "setup_completed",
            True
        )