from sqlalchemy import (DateTime,CheckConstraint,ForeignKey,Integer,Column,String,Boolean,func)
from database.base import Base 
from sqlalchemy.orm import mapped_column


class Activityintervals(Base):
    __tablename__ = "activity_intervals"

    id=Column(Integer,primary_key=True)
    event_id=Column(String,unique=True,nullable=False)
    profile_id=Column(Integer,ForeignKey("browser_profiles.id"))
    page_id=Column(Integer,ForeignKey("pages.id"))
    started_id=Column(DateTime,nullable=False)
    ended_at=Column(DateTime,nullable=False)
    active_seconds=Column(Integer,CheckConstraint("active_seconds >= 0"),nullable=False)
    created_at=mapped_column(DateTime,server_default=func.now(),nullable=False)




