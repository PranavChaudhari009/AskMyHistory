from .base_repository import BaseRepository, load_model


class ProfileRepository(BaseRepository):
    def __init__(self):
        super().__init__(load_model("browser_profiles", "browser_profiles"))

    def get_by_path(self, db, profile_path):
        return self.find_one(db, profile_path=profile_path)

    def get_connected(self, db, skip=0, limit=100):
        return self.find(db, is_connected=True, skip=skip, limit=limit)

    def set_connected(self, db, profile, connected):
        return self.update(db, profile, is_connected=connected)

    def update_last_synced(self, db, profile, synced_at):
        return self.update(db, profile, last_synced_at=synced_at)


profile_repository = ProfileRepository()
