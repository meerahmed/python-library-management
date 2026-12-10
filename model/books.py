from database import Base
from sqlalchemy import Column,Integer,String


class Book(Base):
    __tablename__ = "books"
    id  = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(120))
    isbn = Column(String(50), unique=True)
    category = Column(String(50))
    quantity = Column(Integer)
