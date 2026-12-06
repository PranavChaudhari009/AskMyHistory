from sqlalchemy import (Integer,String,Boolean,DateTime,func,Column)
from sqlalchemy.orm import mapped_column
from database.base import Base;


class Browserprofile(Base):
    __tablename__ = "browser_profiles"


    id = Column(Integer,primary_key = True,autoincrement=True)
    profile_name=Column(String,nullable=False)
    profile_path = Column(String,unique=True,nullable=False)
    browser_type = Column(String,default="chrome",nullable=False)
    is_connected = Column(Boolean,default=False,nullable=False)
    last_synced_at = Column(DateTime,nullable=True)
    created_at = mapped_column(DateTime,server_default=func.now(),nullable=False)
    updated_at = mapped_column(DateTime,server_default=func.now(),onupdate=func.now(),nullable=False)