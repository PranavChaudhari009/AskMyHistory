from sqlalchemy import(Column,Integer,String,Boolean,func,DateTime,ForeignKey)
from sqlalchemy.orm import mapped_column
from database.base import Base

class Pages(Base):
    __tablename__ = "pages"

    id=Column(Integer,primary_key=True,autoincrement=True)
    url=Column(String,unique=True,nullable=False)
    title=Column(String,nullable=True)
    domain=Column(String,nullable=False)
    categories_id=Column(Integer,ForeignKey("categories.id"))
    first_seen_at = Column(DateTime,server_default=func.now(),nullable=False)
    last_seen_at = Column(DateTime,server_default=func.now(),nullable=False)
    updated_at = mapped_column(DateTime,server_default=func.now(),onupdate=func.now(),nullable=False)

