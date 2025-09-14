from fastapi import FastAPI
from app.todo.models import *
from app.todo.router import api
from app.auth.router import api_auth
from app.utils.db import Base,db_init



app=FastAPI()
app.include_router(api)
app.include_router(api_auth)
Base.metadata.create_all(bind=db_init)

@app.get("/test")
def home():
    return {"message":"welcome to Todolist"}