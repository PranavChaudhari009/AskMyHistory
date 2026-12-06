from sqlalchemy import (DateTime,CheckConstraint,String,Integer,Column,Boolean,ForeignKey,func)
from sqlalchemy.orm import mapped_column
from database.base import Base

class Wellbeinggoals(Base):
    __tablename__ = "wellbeing_goals"

    id=Column(Integer,primary_key=True)
    profile_id=Column(Integer,ForeignKey("browser_profiles.id"))
    goal_name=Column(String,nullable=False)
    goal_type=Column(String,nullable=False)
    domain=Column(String,nullable=True)
    category_id=Column(Integer,ForeignKey("categories.id"),nullable=True)
    target_minutes=Column(Integer, CheckConstraint("target_minutes > 0"),nullable=False)
    period=Column(String,default="daily",nullable=False)
    enabled=Column(Boolean,default=True,nullable=False)
    created_at=mapped_column(DateTime,server_default=func.now(),nullable=False)
    updated_at=mapped_column(DateTime,server_default=func.now(),onupdate=func.now(),nullable=False)

