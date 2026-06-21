
from fastapi import APIRouter,Depends, status, HTTPException, Response
from sqlalchemy.orm import Session
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from app.database import get_db

from app import schema
from app import models
from app import utils
from app import oath2
router=APIRouter(
    prefix="/auth"
)

@router.post("/login")
def login(user_credentials:OAuth2PasswordRequestForm=Depends(), db:Session=Depends(get_db)):
    user=db.query(models.User).filter(models.User.email==user_credentials.username).first()

    if user is None:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Invalid Credentials No Such User Exists")
    if not utils.verify(user_credentials.password,user.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Invalid Credentials")
    my_data={"user_id":user.id}
    access_token=oath2.create_access_token(data=my_data)
    return { "access_token":access_token,"token_type":"bearer" }



