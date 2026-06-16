import time
from typing import Optional

from fastapi import  FastAPI,status,Response,HTTPException,Depends
from fastapi.params import Body
import psycopg2
from psycopg2.extras import RealDictCursor
from pydantic import BaseModel
from app.database import engine,SessionLocal
from sqlalchemy.orm import Session
from app import models
from app import schema
from app.database import get_db


models.Base.metadata.create_all(bind=engine)
app=FastAPI()



myPosts=[
  {
    'id':1,
    'title':"title of post1",
    "content":"Content of post1"
  },
   {
    'id':2,
    'title':"title of post2",
    "content":"Content of post2"
  }
]

def find_index(id):
  for i,p in enumerate(myPosts):
    if p['id']==id:
      return i

  return -1
published:bool=True


try:
  conn=psycopg2.connect(
    host="localhost",
    database='postgres',user='postgres',password='1234',
    cursor_factory=RealDictCursor
    )
  cursor=conn.cursor()
  print("Database connection was succesful")
except Exception as error:
  print("Connection to Database Failed")
  print("Error: ,",error)
  time.sleep()

finally:
  print("finally printing")


# this @ is a decorator to show that it is not just a method it is an api method
# if we have multiple methods with same path then it will find first match
@app.get("/")
async def root():
  return {"message":"Hello world"}

@app.get('/sqlaclchemy')
def test_posts(db:Session=Depends(get_db)):
  posts= db.query(models.Post).all()

  return {
    'status':"Success",
    'posts':posts
  }


@app.get('/posts',response_model=list[schema.PostResponse])
def get_post(db:Session=Depends(get_db) ):
  posts=db.query(models.Post).all()
  return posts


@app.post("/posts",status_code=status.HTTP_201_CREATED,response_model=schema.PostResponse)
def create_posts(post:schema.CreatePost,db:Session=Depends(get_db) ):
  try:
 
    print(f"before creating post {post}")
    new_post=models.Post(
      **post.dict()
 
    )
    print(f"after creating post {new_post}")
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


  except Exception as error:
    return {
      "message":"Failed to create post",
       "error":error
    }

@app.get("/posts/{id}", response_model=schema.PostResponse)
async def get_post(id:int,db:Session=Depends(get_db)):
  try:

  
    post= db.query(models.Post).filter(models.Post.id==id).first()
    print(post)
    if post is None:
      raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} does not exists")
    else :
      return post

  except Exception as error:
    return  {
        "message":"Failed to fetch",
        "error":error
      }



@app.delete('/posts/{id}')
def delete_posts(id:int,db:Session=Depends(get_db)):
  print("inside the method")
  try:
    post =db.query(models.Post).filter(models.Post.id==id).first()

    if post is None:
      raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} does not exists")
      
      # {
      #   "message":"NO Such post",

      #  "erorr": HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} does not exists")}
    else :
      post.delete()
      db.commit()

      return post
  except Exception as error:
    return HTTPException(detail=error.args)
  

@app.put('/posts/{id}')
def update_post(id:int, post:schema.CreatePost, db:Session=Depends(get_db)):
  try:
    post_query=db.query(models.Post).filter(models.Post.id==id)
    old_post=post_query.first()


    if old_post is None:
     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} does not exists")
    
    post_query.update(post.dict(),synchronize_session=False)
    db.commit()
    return {
        "data": post_query.first(),
        "message": "Post updated successfully"
    }

  except Exception as error:
   print("eeror is ",error)
   return HTTPException(detail=error.args)

  finally:
     print("finallu block of update post")


