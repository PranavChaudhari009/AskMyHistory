from sqlalchemy import (Column,Integer,Boolean,String,func,String)
from sqlalchemy.orm import mapped_column
from database.base import Base


class Categories(Base):

    __tablename__ = "categories"

    id = Column(Integer,primary_key=True,autoincrement=True)
    name = Column(String,unique=True,nullable=False)
    description=Column(String,nullable=True)
    color = Column(String,nullable=True)
    productivity_type = Column(String,nullable=False)
    created_at = mapped_column(String,server_default=func.now(),nullable=False)
    