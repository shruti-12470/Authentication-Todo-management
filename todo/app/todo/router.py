from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.utils.db import get_db
from app.todo.dtos import TodoSchema,UserSchema
from app.todo.controller import *
from app.utils.helper import is_authenticated


api=APIRouter(prefix="/u")

@api.post("/user")
def createUser(body:UserSchema,db:Session=Depends(get_db)):
    return create_user(body,db)

@api.get("/user")
def getUser(db:Session=Depends(get_db),user:User=Depends(is_authenticated)):
    return get_user(db,user)

@api.put("/user")
def updateUser(body:UserSchema,db:Session=Depends(get_db),user:User=Depends(is_authenticated)):
    return update_user(body,db,user)

@api.delete("/user")
def deleteUser(db:Session=Depends(get_db),user:User=Depends(is_authenticated)):
    return delete_user(db,user)



@api.post("/todo")
def createTodo(body:TodoSchema,db:Session=Depends(get_db),user:User=Depends(is_authenticated)):
    return create_todo(body,db,user)

@api.get("/todo")
def getTodo(db:Session=Depends(get_db),user:User=Depends(is_authenticated)):
    return get_todo(db,user)


@api.put("/todo")
def updateTodo(todo_id:int,body:TodoSchema,db:Session=Depends(get_db),user:User=Depends(is_authenticated)):
    return update_todo(todo_id,body,db,user)

@api.delete("/todo")
def deleteTodo(todo_id:int,db:Session=Depends(get_db),user:User=Depends(is_authenticated)):
    return delete_todo(todo_id,db,user)