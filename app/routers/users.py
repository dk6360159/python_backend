from app import schema
from app import models

from fastapi import status,Depends,HTTPException,APIRouter
from sqlalchemy.orm import Session
from app.database import get_db
from app import utils

router=APIRouter(
  prefix="/users"
)

@router.post('/',status_code=status.HTTP_201_CREATED,response_model=schema.UserResponse)
def create_user(user:schema.UserCreate, db:Session=Depends(get_db)):
#hash the password -user.password
  hashed_password=utils.hash(user.password)
  user.password=hashed_password

  new_user=models.User(**user.dict())

  db.add(new_user)
  db.commit()
  db.refresh(new_user)
  return new_user

@router.get("/",response_model=list[schema.UserResponse])
def get_all_users(db:Session=Depends(get_db)):
  users=db.query(models.User)
  return users



@router.get('//{id}',response_model=schema.UserResponse)
def get_user(id:int,db:Session=Depends(get_db)):
  user=db.query(models.User).filter(models.User.id==id).first()

  if user is None:
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,details=f"User not found with id= {id}")
  return user

  




