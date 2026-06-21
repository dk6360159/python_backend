from app.database import Base
from sqlalchemy import TIMESTAMP, Column,Integer,String,Boolean, text,ForeignKey
from sqlalchemy.orm import relationship
class Post(Base):
  __tablename__="posts"
  id=Column(Integer,primary_key=True,nullable=False)
  title=Column(String,nullable=False)
  content=Column(String,nullable=False)
  published=Column(Boolean,default=True)
  owner_id=Column(Integer,ForeignKey("users.id",ondelete="CASCADE"),nullable=False)

  owner=relationship("User")




class User(Base):
  __tablename__="users"
  id=Column(Integer,primary_key=True)
  email=Column(String,nullable=False,unique=True)
  password=Column(String,nullable=False)
  created_at=Column(TIMESTAMP(timezone=True),server_default=text('now()'),nullable=False)
  phone_number=Column(String,nullable=True)


class Votes(Base):
  __tablename__="votes"
  # id=Column(Integer,primary_key=True)
  post_id=Column(Integer,ForeignKey("posts.id",ondelete="CASCADE"),nullable=False,primary_key=True)
  user_id=Column(Integer,ForeignKey("users.id",ondelete="CASCADE"),nullable=False,primary_key=True)


  