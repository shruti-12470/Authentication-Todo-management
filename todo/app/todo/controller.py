from fastapi import HTTPException,status,Depends
from sqlalchemy.orm import Session
from app.todo.models import Todo,User
from app.todo.dtos import UserSchema,TodoSchema
from app.utils.helper import is_authenticated
from app.utils.db import get_db

from passlib.context import CryptContext


#-----------------User-------------------


pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")


def get_password_hash(password):
    return pwd_context.hash(password)


def create_user(body:UserSchema,db:Session):
    existing_user=db.query(User).filter(User.username==body.username).first()
    if existing_user:
           raise HTTPException(status_code=409,detail={"error":"User allready exist for this username"})
            
    
    hp=get_password_hash(body.password)

    newUser=User(username=body.username,
                 hass_password=hp,
                 email=body.email,
                 mobile=body.mobile,
                 name=body.name)
    
    db.add(newUser)
    db.commit()
    db.refresh(newUser)
    

    return {"status":"OK","user":newUser}


def get_user(db:Session,user:User):
        
    todos=db.query(Todo).filter(Todo.user_id==user.id).all()

    return{
            "user":{
                "id":user.id,
                "name":user.name ,
                "email":user.email,
                "username":user.username,
                "mobile":user.mobile,
            },
            "todos":todos
        } 
           

def update_user(db:Session,body:UserSchema,user:User):
    user=db.query(User).filter(User.id==user.id).first()
    if not user:
       raise HTTPException ( status_code=status.HTTP_400_BAD_REQUEST,
            detail="User not found")

    user.name=body.name 
    user.email=body.email
    user.username=body.username
    user.mobile=body.mobile
    user.password=pwd_context.hash(body.password)

    db.commit()
    db.refresh(user)
    return {"status":"OK","User":user}

def delete_user(db:Session,user:User):
    db.delete(user)
    db.commit()
    return {"status":"OK","message":"user deleted succesfully"}


#-----------------todos-------------------

def create_todo(body:TodoSchema,db:Session,user:User):


    new_todo=Todo(
         description=body.description,
         priority=body.priority,
         start_date=body.start_date,
         end_date=body.end_date,
         user_id=user.id
    )
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return {"status":"OK","todo":new_todo}

def get_todo(db:Session,user:User):
    todo=db.query(Todo).filter(Todo.user_id==user.id).first()
    if not todo:
             raise HTTPException ( status_code=status.HTTP_404_NOT_FOUND,
            detail="No todos found for this user")
    return todo
         



def update_todo(todo_id:int,body:TodoSchema,db:Session,user:User):
    todo=db.query(Todo).filter(Todo.id==todo_id,Todo.user_id==user.id).first()
    if not todo:
        raise HTTPException ( status_code=status.HTTP_404_NOT_FOUND,
        detail="todo not found")
    
    todo.description = body.description
    todo.priority = body.priority
    todo.start_date = body.start_date
    todo.end_date = body.end_date

    db.commit()
    db.refresh(todo)

    return {"status": "OK", "todo": todo}

def delete_todo(todo_id:int,db:Session,user:User):
    todo=db.query(Todo).filter(Todo.id==todo_id,Todo.user_id==user.id).first()
    if not todo:
        raise HTTPException ( status_code=status.HTTP_404_NOT_FOUND,
        detail="Todo not found or you are unauthorized")

    db.delete(todo)
    db.commit()
    return {"status":"OK","message":"todo  deleted succesfully"}



    




