from sqlalchemy import Column, Integer, String, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from app.config.database import Base
from app.enums.enums import TableName


class BookModel(Base):
    __tablename__ =TableName.BOOK
    id = Column(Integer, primary_key= True,autoincrement=True)
    title = Column(String,nullable = False)
    author = Column(String, nullable = False)
    genre = Column(String, nullable= False)
    published_year = Column(Integer, nullable= False)
    available = Column(Boolean, nullable= False)

    reviews = relationship("ReviewModel",back_populates="book")