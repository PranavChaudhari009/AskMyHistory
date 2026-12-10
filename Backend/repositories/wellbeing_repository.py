from .base_repository import BaseRepository, load_model


class WellbeingRepository(BaseRepository):
    def __init__(self):
        super().__init__(load_model("wellbeing_goals", "wellbeing_goals"))

    def get_by_profile_id(self, db, profile_id, skip=0, limit=100):
        return self.find(db, profile_id=profile_id, skip=skip, limit=limit)

    def update_goal(self, db, goal, **changes):
        return self.update(db, goal, **changes)


wellbeing_repository = WellbeingRepository()
