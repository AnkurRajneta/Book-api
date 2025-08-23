from sqlalchemy import Column, Integer, String, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from app.config.database import Base
from app.enums.enums import TableName


class ReviewModel(Base):
    __tablename__ =TableName.REVIEW

    id = Column(Integer, primary_key=True)
    comment = Column(String, nullable= False)
    book_id = Column(Integer, ForeignKey("books.id"))
    user_id = Column(Integer, ForeignKey("user.id") )


    book = relationship("BookModel", back_populates="reviews")
    user = relationship("UserModel", back_populates="reviews")


   

