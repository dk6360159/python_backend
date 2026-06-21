
from app import main
from app.database import get_db
from app import models
from app import schema
from app import oath2
from typing import Optional

from fastapi import Depends,status,HTTPException,APIRouter
from sqlalchemy.orm import Session
from sqlalchemy import func

router=APIRouter(
  prefix="/posts"
)





@router.get('/',response_model=list[schema.PostResponseOut])
def get_post(db:Session=Depends(get_db),current_user:int=Depends(oath2.get_current_user) ,limit:int=3 ,search:Optional[str]=""):
  print(current_user)
  print(current_user.email)
  print(f"current limit is {limit}")
  posts=db.query(models.Post).filter(models.Post.title.contains(search)).limit(limit)

  result=db.query(models.Post,func.count(models.Votes.post_id).label("votes")).join(models.Votes,models.Post.id==models.Votes.post_id,isouter=True).group_by(models.Post.id).all()

  return result


@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schema.PostResponseOut)
def create_posts(post:schema.CreatePost,db:Session=Depends(get_db),current_user:int=Depends(oath2.get_current_user)):
  try:
 
    print(f"before creating post {post}")
    new_post=models.Post(
      owner_id=current_user.id,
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

@router.get("/{id}", response_model=schema.PostResponse)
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



@router.delete('/{id}')
def delete_posts(id:int,db:Session=Depends(get_db),current_user:int=Depends(oath2.get_current_user)):
  print("inside the method")
  try:
    post =db.query(models.Post).filter(models.Post.id==id).first()

    if post is None:
      raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} does not exists")

    if post.owner_id !=current_user.id:
      raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Not authorized to perform this operation")
   
    post.delete()
    db.commit()

    return post
  except Exception as error:
    raise error
  

@router.put('/{id}')
def update_post(id:int, post:schema.CreatePost, db:Session=Depends(get_db),current_user:int=Depends(oath2.get_current_user)):
  try:
    post_query=db.query(models.Post).filter(models.Post.id==id)
    old_post=post_query.first()


    if old_post is None:
     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} does not exists")
    
    if old_post.owner_id !=current_user.id:
      raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Not authorized to perform this operation")
   
    post_query.update(post.dict(),synchronize_session=False)
    db.commit()
    return {
        "data": post_query.first(),
        "message": "Post updated successfully"
    }

  except Exception as error:
   print("eeror is ",error)
   raise error

  finally:
     print("finallu block of update post")


