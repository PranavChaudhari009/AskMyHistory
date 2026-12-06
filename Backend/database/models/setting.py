from sqlalchemy import (Column,Integer,String,Boolean,DateTime,func)
from sqlalchemy.orm import mapped_column
from database.base import Base

class Setting(Base):
    __tablename__ = "settings"

    key=Column(String,primary_key=True)
    value=Column(String,nullable=False)
    updated_at=mapped_column(DateTime, server_default=func.now(),onupdate=func.now(),nullable=False)
   
    
