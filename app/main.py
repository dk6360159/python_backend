from fastapi import  FastAPI
from app.database import engine,SessionLocal
from app import models
from app.routers import posts,users,authentication,votes


# models.Base.metadata.create_all(bind=engine)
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




# this @ is a decorator to show that it is not just a method it is an api method
# if we have multiple methods with same path then it will find first match
@app.get("/")
async def root():
  return {"message":"Hello world"}

# @app.get('/sqlaclchemy')
# def test_posts(db:Session=Depends(get_db)):
#   posts= db.query(models.Post).all()

#   return {
#     'status':"Success",
#     'posts':posts
#   }

app.include_router(posts.router)
app.include_router(users.router)
app.include_router(authentication.router)
app.include_router(votes.router)