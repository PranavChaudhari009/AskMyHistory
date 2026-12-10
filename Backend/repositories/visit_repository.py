from sqlalchemy import select, func
from database.models.pages import Pages
from .base_repository import BaseRepository, load_model


class VisitRepository(BaseRepository):
    def __init__(self):
        super().__init__(load_model("visits", "visits"))

    def _profile(self, stmt, profile_id):
        if profile_id is not None:
            stmt = stmt.where(self.column("profile_id") == profile_id)
        return stmt

    def _recent(self, db, stmt, skip=0, limit=100):
        return self._list(db, stmt, skip, limit, (self.column("visited_at").desc(),))

    def get_all(self, db, skip=0, limit=100):
        return self._recent(db, select(self.model), skip, limit)

    def get_by_page_id(self, db, page_id, skip=0, limit=100):
        return self._recent(db, select(self.model).where(self.column("page_id") == page_id), skip, limit)

    def get_by_profile_id(self, db, profile_id, skip=0, limit=100):
        return self._recent(db, self._profile(select(self.model), profile_id), skip, limit)

    def _date_range(self, stmt, start_date, end_date, profile_id):
        if start_date >= end_date:
            raise ValueError("start_date must precede end_date")
        col = self.column("visited_at")
        return self._profile(stmt.where(col >= start_date, col < end_date), profile_id)

    def get_by_date_range(self, db, start_date, end_date, profile_id=None, skip=0, limit=100):
        return self._recent(db, self._date_range(select(self.model), start_date, end_date, profile_id), skip, limit)

    def _domain(self, stmt, domain, profile_id):
        stmt = stmt.join(Pages, self.column("page_id") == Pages.id).where(Pages.domain == domain)
        return self._profile(stmt, profile_id)

    def get_by_domain(self, db, domain, profile_id=None, skip=0, limit=100):
        return self._recent(db, self._domain(select(self.model), domain, profile_id), skip, limit)

    def get_latest_visit(self, db, profile_id):
        results = self.get_by_profile_id(db, profile_id, limit=1)
        return results[0] if results else None

    def get_by_source_visit_id(self, db, profile_id, source_visit_id):
        return self.find_one(db, profile_id=profile_id, source_visit_id=source_visit_id)

    def exists(self, db, profile_id, source_visit_id):
        return super().exists(db, profile_id=profile_id, source_visit_id=source_visit_id)

    def count_by_profile(self, db, profile_id):
        return self.count(db, profile_id=profile_id)

    def count_by_page(self, db, page_id):
        return self.count(db, page_id=page_id)

    def count_by_domain(self, db, domain, profile_id=None):
        stmt = select(func.count()).select_from(self.model)
        return db.scalar(self._domain(stmt, domain, profile_id)) or 0

    def count_by_date_range(self, db, start_date, end_date, profile_id=None):
        stmt = select(func.count()).select_from(self.model)
        return db.scalar(self._date_range(stmt, start_date, end_date, profile_id)) or 0


visit_repository = VisitRepository()
