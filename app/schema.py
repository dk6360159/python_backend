
# this BaseModel is coming from pydantic it auto valid all the fields data types
from typing import Optional

from pydantic import BaseModel


class PostBase(BaseModel):
  id:Optional[int]
  title:str
  content:str
  published:bool=True

class CreatePost(PostBase):
  pass

class PostResponse(PostBase):

  class Config:
    orm_mode=True
 