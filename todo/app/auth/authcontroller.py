from datetime import datetime,timedelta,timezone
from typing import Annotated
import jwt

from fastapi import Depends,HTTPException,Request
from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm
from jwt.exceptions import InvalidTokenError
from passlib.context import CryptContext
from app.auth.dtos import UserLoginSchema
from sqlalchemy.orm import Session
from app.todo.models import User

SECRET_KEY="TYUIK345678DSVBN56789ODHSFGHJK890OJN"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=30




pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")



def verify_password(plain_password,hashed_password):
    return pwd_context.verify(plain_password,hashed_password)

def get_user_by_username(username:str,db:Session):
    user=db.query(User).filter(User.username==username).first()
    if not user:
        return None
    
    return user


def login(body:UserLoginSchema,db:Session):
    currentUser=get_user_by_username(body.username,db)
    if not currentUser:
        raise HTTPException(status_code=404,detail={"error":"User not found"})
    
    varify_pass=verify_password(body.password,currentUser.hass_password)
    if not varify_pass:
        raise HTTPException(status_code=404,detail={"error":"password not found"})
    
    expire= datetime.now(timezone.utc)+timedelta(minutes=30)
    token=jwt.encode({"username":currentUser.username,"exp":expire},SECRET_KEY,algorithm=ALGORITHM)
    return {"token":token,"message":"You Loggedin Successfully!"}



    
def userProfile(db:Session,user:User):
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "mobile": user.mobile,
        "name": user.name
    }