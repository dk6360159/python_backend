import time
from typing import Optional

from fastapi import  FastAPI,status,Response,HTTPException,Depends
from fastapi.params import Body
import psycopg2
from psycopg2.extras import RealDictCursor
from pydantic import BaseModel
from temp.database import engine,SessionLocal
from sqlalchemy.orm import Session
from app import models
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

# this BaseModel is coming from pydantic it auto valid all the fields data types
class Post(BaseModel):
  id:Optional[int]
  title:str
  content:str
  published:bool=True


try:
  conn=psycopg2.connect(
    host="localhost",
    database='dinesh',user='postgres',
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


@app.get('/posts')
def get_post(db:Session=Depends(get_db) ):
  # cursor.execute("""SELECT * FROM posts """)
  # posts=cursor.fetchall()
  # print(posts)
  posts=db.query(models.Post).all()
  return posts


@app.post("/posts",status_code=status.HTTP_201_CREATED)
def create_posts(post:Post,db:Session=Depends(get_db) ):
  try:
    #  print("before executing method")
    #  cursor.execute(""" INSERT INTO posts (title,content,published) VALUES(%s,%s,%s) returning *""",(new_post.title,new_post.content,new_post.published))
    #  print("after creating")
    #  newly_post=cursor.fetchone()
    #  conn.commit()
    print(f"before creating post {post}")
    new_post=models.Post(
      **post.dict()
      # id=post.id,
      # title=post.title,
      # content=post.content,
      # published=post.published
    )
    print(f"after creating post {new_post}")
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return {"message":"Post created Succefully ","data":new_post}


  except Exception as error:
    return {
      "message":"Failed to create post",
       "error":error
    }

@app.get("/posts/{id}")
async def get_post(id:int,db:Session=Depends(get_db)):
  try:

    # cursor.execute(""" SELECT * FROM posts where id=%s """,(str(id)))
    # post=cursor.fetchone()
    post= db.query(models.Post).filter(models.Post.id==id).first()
    print(post)
    if post is None:
      return {
        "message":f"There is no Post with id:{id}"
      }
    else :
      return {
        "message":"Post fetched Succesfully",
        "data":post
      }

  except Exception as error:
    return  {
        "message":"Failed to fetch",
        "error":error
      }

  # print(f"getting is is {id}")
  # print(type(id))
  # for post in myPosts:
  #   print(type(post))
  #   print(post)
  #   if post["id"]==id:
  #     return post
  # raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id: {id} was not found")
# title str, content str, category, Bool


@app.delete('/posts/{id}')
def delete_posts(id:int):
  print("inside the method")
  try:
    cursor.execute("""DELETE FROM posts where id=%s returning *""",(str(id)))
    post=cursor.fetchone()
    if post is None:
      return {
        "message":"NO Such post",

       "erorr": HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} does not exists")}
    else :
      conn.commit()
      return {
        "message":"Succesfully Deleted Post",
        "data":post}
  except Exception as error:
    return HTTPException(detail=error.args)
















# from fastapi import FastAPI, Depends, HTTPException
# from fastapi.middleware.cors import CORSMiddleware
# from pydantic import BaseModel, EmailStr
# from sqlalchemy.ext.asyncio import AsyncSession
# from sqlalchemy.orm import session
# from sqlalchemy import select
# import models
# from my_models import Product
# from database import SessionLocal,engine
# import database_models

# app=FastAPI(title="Max Native Postgres Backend")
# app.add_middleware(
#   CORSMiddleware

# )
# myProducts=[
#   Product(id=1,name="Dinesh",description="happy to see this product", price=434, quantity=23)
# ]
# database_models.Base.metadata.create_all(bind=engine)

# def get_db():
#   db=SessionLocal()
#   try:
#     yield db
#   finally :
#     db.close()



# def init_db():
#   db=SessionLocal()
#   count=db.query(database_models.Product).count
#   if count==0:
#     for product in myProducts:
#       db.add(database_models.Product(**product.model_dump()))
#     db.commit()
#     print("data is inserted")
#   else :
#     print("count is not zero")
# init_db()


# @app.get("/")
# def greet():
#   return "Hello Dinesh Bhati"

# @app.get('/getAllProdcuts')
# def get_all_products(db:session=Depends(get_db)):
#   db_products=db.query(database_models.Product).all()
#   return db_products

# @app.get('/product/{id}')
# def get_product_by_id(id:int, db:session=Depends(get_db)):
#   db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()

#   if db_product:
#     return db_product
#   return "Product not Fount"

# @app.post('/add/product')
# def add_product( myProduct:Product,db:session=Depends(get_db)):
#    db.add(database_models.Product(**myProduct.model_dump()))
#    db.commit()
#    return myProduct

# @app.put('/product')
# def update_product( myProduct:Product,id:int,db:session=Depends(get_db)):
#     db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
#     if db_product:
#       db_product.name=myProduct.name
#       db_product.description=myProduct.description
#       db_product.price=myProduct.price
#       db_product.quantity=myProduct.quantity
#       db.commit()
#       return "Product updated"

#     else:
#       return "Product Not Found"

# @app.delete('/product')
# def delete_product(id:int,db:session=Depends(get_db)):
#     db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
#     if db_product:
#       db.delete(db_product)
#       db.commit()
#       return "Product deleted"

#     else:
#       return "Product Not Found"





# # @app.on_event("startup")
# # async def startup_event():
# #     async with async_engine.begin() as conn:
# #         # FIX: Changed create_create_all to create_all
# #         await conn.run_sync(Base.metadata.create_all)



# # @app.post("/api/v1/users", status_code=201)
# # async def register_user(payload: UserCreateSchema, db: AsyncSession = Depends(get_db_session)):
# #     query = select(models.UserModel).where(models.UserModel.email == payload.email)
# #     result = await db.execute(query)
# #     existing_user = result.scalar_one_or_none()

# #     if existing_user:
# #         raise HTTPException(status_code=400, detail="This email is already registered")

# #     new_user = models.UserModel(
# #         full_name=payload.full_name,
# #         email=payload.email
# #     )
# #     db.add(new_user)
# #     await db.flush()  # Populates new_user.id
# #     await db.commit() # FIX: Commits the transaction permanently to localdb!

# #     return {
# #         "success": True,
# #         "user_id": new_user.id,
# #         "message": f"Successfully created user account for {new_user.full_name}"
# #     }

