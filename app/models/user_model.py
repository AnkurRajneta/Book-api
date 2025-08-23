from sqlalchemy import Column, Integer, String,Enum
from sqlalchemy.orm import relationship
from app.config.database import Base
from app.enums.enums import TableName,UserRoleEnum

class UserModel(Base):
    __tablename__ = TableName.USER
    id = Column(Integer, primary_key= True)
    username = Column(String, nullable = False)
    email = Column(String, nullable= False)
    password = Column(String, nullable= False)
    role = Column(Enum(UserRoleEnum),nullable=False)

    reviews = relationship("ReviewModel",back_populates="user")
    