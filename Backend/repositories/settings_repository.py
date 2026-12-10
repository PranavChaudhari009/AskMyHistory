from .base_repository import BaseRepository, load_model


class SettingsRepository(BaseRepository):
    def __init__(self):
        super().__init__(load_model("setting", "settings"))

    def get_by_key(self, db, key):
        return self.find_one(db, key=key)

    def get_value(self, db, key, default=None):
        record = self.get_by_key(db, key)
        return default if record is None else record.value

    def set_value(self, db, key, value):
        # Pass value in the format expected by your mapped column (e.g. JSON).
        record = self.get_by_key(db, key)
        if record is None:
            return self.create(db, self.model(key=key, value=value))
        return self.update(db, record, value=value)


settings_repository = SettingsRepository()
