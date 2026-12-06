from sqlalchemy import (Column,Integer,DateTime,Boolean,String,ForeignKey,func)
from database.base import Base
from sqlalchemy.orm import mapped_column

class SearchDocuments(Base):
    __tablename__ = "search_documents"

    id=Column(Integer,primary_key=True)
    page_id=Column(Integer,ForeignKey("pages.id"))
    visit_id=Column(Integer,ForeignKey("visits.id"))
    document_type=Column(String,nullable=False)
    content=Column(String,nullable=False)
    content_hash=Column(String,nullable=False)
    vector_id=Column(String,unique=True)
    embedding_model=Column(String,nullable=True)
    indexed_at=Column(DateTime,nullable=True)
    created_at=mapped_column(DateTime,server_default=func.now(),nullable=False)
    updated_at=mapped_column(DateTime,server_default=func.now(),onupdate=func.now(),nullable=False)
