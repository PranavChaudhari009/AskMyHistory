from .base_repository import BaseRepository, load_model


class IndexJobRepository(BaseRepository):
    def __init__(self):
        super().__init__(load_model("index_jobs", "index_jobs"))

    def get_by_status(self, db, status, skip=0, limit=100):
        return self.find(db, status=status, skip=skip, limit=limit)

    def update_status(self, db, job, status):
        return self.update(db, job, status=status)


index_job_repository = IndexJobRepository()
