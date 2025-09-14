from sqlalchemy import Column,Integer,String,ForeignKey,Date
from sqlalchemy.orm import relationship
from app.utils.db import Base



class User(Base):
    __tablename__ = "user"

    id=Column(Integer,primary_key=True)
    name=Column(String,nullable=False)
    email=Column(String,unique=True)
    username=Column(String,unique=True)
    hass_password=Column(String)
    mobile=Column(Integer,unique=True)


class Todo(Base):  
    __tablename__ = "todo"

    id=Column(Integer,primary_key=True)
    description=Column(String)
    priority=Column(String)
    start_date=Column(Date)
    end_date=Column(Date)
    user_id=Column(Integer,ForeignKey("user.id"))
    