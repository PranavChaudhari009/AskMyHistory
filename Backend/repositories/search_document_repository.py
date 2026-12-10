from sqlalchemy import select
from .base_repository import BaseRepository, load_model


class SearchDocumentRepository(BaseRepository):
    def __init__(self):
        super().__init__(load_model("search_documents", "search_documents"))

    def get_by_page_id(self, db, page_id, skip=0, limit=100):
        return self.find(db, page_id=page_id, skip=skip, limit=limit)

    def get_by_visit_id(self, db, visit_id, skip=0, limit=100):
        return self.find(db, visit_id=visit_id, skip=skip, limit=limit)

    def get_by_vector_id(self, db, vector_id):
        if vector_id is None:
            raise ValueError("vector_id must not be None")
        return self.find_one(db, vector_id=vector_id)

    def get_unindexed(self, db, skip=0, limit=100):
        stmt = select(self.model).where(self.column("indexed_at").is_(None))
        return self._list(db, stmt, skip, limit)

    def mark_indexed(self, db, document, vector_id, embedding_model, indexed_at):
        return self.update(db, document, vector_id=vector_id, embedding_model=embedding_model, indexed_at=indexed_at)


search_document_repository = SearchDocumentRepository()
