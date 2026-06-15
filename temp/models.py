from pydantic import BaseModel

class Product(BaseModel):
  id:int
  name:str
  description:str
  price:float
  quatity:int

# from datetime import datetime
# from sqlalchemy import String, Integer, DateTime, ForeignKey
# from sqlalchemy.orm import Mapped, mapped_column, relationship
# from database import Base

# class UserModel(Base):
#   __tablename__='users'
#   id:Mapped[int] = mapped_column(Integer,primary_key=True, autoincrement=True)
#   full_name: Mapped[str]=mapped_column(String(100),nullable=False)
#   email:Mapped[str]=mapped_column(String(255),unique=True,nullable=False, index=True)
#   created_at:Mapped[datetime]=mapped_column(DateTime,default=datetime.utcnow)

#   transactions:Mapped[list["TransactionModel"]]=relationship(back_populates="user",cascade="all, delete-orphan")

# class TransactionModel(Base):
#   __tablename__="transactions"
#   id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True)
#   amount:Mapped[int]=mapped_column(Integer,nullable=False)
#   description:Mapped[str]=mapped_column(String(255),nullable=True)
#   created_at:Mapped[datetime]=mapped_column(DateTime, default=datetime.utcnow)

#   user_id:Mapped[int]=mapped_column(Integer,ForeignKey("users.id",ondelete="CASCADE"),nullable=False)
#   user: Mapped["UserModel"]=relationship(back_populates="transactions")

