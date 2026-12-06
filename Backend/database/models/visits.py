from sqlalchemy import (String,Column,Integer,func,DateTime,ForeignKey)
from sqlalchemy.orm import mapped_column
from database.base import Base

class Visits(Base):
    __tablename__ = "visits"

    id=Column(Integer,primary_key=True)
    page_id=Column(Integer,ForeignKey("pages.id"))
    profile_id=Column(Integer,ForeignKey("browser_profiles.id"))
    source_visit_id=Column(String,nullable=True)
    visited_at = Column(DateTime,nullable=False)
    page_title = Column(String,nullable=True)
    search_query = Column(String,nullable=True)
    transition_type=Column(String,nullable=True)
    source=Column(String,nullable=False)
    created_at=mapped_column(DateTime,server_default=func.now(),nullable=False)