from sqlalchemy import (CheckConstraint,String,Integer,DateTime,Column,ForeignKey,func)
from sqlalchemy.orm import mapped_column
from database.base import Base

class Indexjobs(Base):
    __tablename__ = "index_jobs"

    id=Column(Integer,primary_key=True)
    document_id=Column(Integer,ForeignKey("search_documents.id"))
    status=Column(String,CheckConstraint(
        "status IN ('pending', 'processing', 'completed', 'failed')"
    ), default="pending",nullable=False)
    operation=Column(String,CheckConstraint("operation IN ('upsert', 'delete')"),nullable=False)
    retry_count=Column(Integer,CheckConstraint("retry_count >= 0"),default=0,nullable=False)
    error_message=Column(String,nullable=True)
    created_id=mapped_column(DateTime,server_default=func.now(),nullable=False)
    started_at=Column(DateTime,nullable=True)
    finished_at=Column(DateTime,nullable=True)
    next_retry_at=Column(DateTime,nullable=True)
