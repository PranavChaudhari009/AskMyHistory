from .base_repository import BaseRepository, load_model


class ActivityRepository(BaseRepository):
    def __init__(self):
        super().__init__(load_model("activity_intervals", "activity_intervals"))

    def get_by_page_id(self, db, page_id, skip=0, limit=100):
        return self.find(db, page_id=page_id, skip=skip, limit=limit)

    def get_by_profile_id(self, db, profile_id, skip=0, limit=100):
        return self.find(db, profile_id=profile_id, skip=skip, limit=limit)

    def get_by_date_range(self, db, start, end, *, time_column, profile_id=None, skip=0, limit=100):
        # Caller supplies the actual interval start column from its model.
        from sqlalchemy import select
        if start >= end:
            raise ValueError("start must precede end")
        col = self.column(time_column)
        stmt = select(self.model).where(col >= start, col < end)
        if profile_id is not None:
            stmt = stmt.where(self.column("profile_id") == profile_id)
        return self._list(db, stmt, skip, limit, (col.desc(),))


activity_repository = ActivityRepository()
