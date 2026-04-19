from app.db import Base
from sqlalchemy import Column, Integer, String, ForeignKey
from pydantic import BaseModel
from sqlalchemy.orm import relationship



class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, index=True)
    company = Column(String, index=True)
    city = Column(String, index=True)
    description = Column(String, index=True)
    email = Column(String, unique=True, index=True)

class UserCreate(BaseModel):
    name: str
    company: str
    city: str
    description: str = None
    email: str

class Post_Exam(Base):
    __tablename__ = "post_exams"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    course_id = Column(Integer, ForeignKey("courses.id"))
    professor_id = Column(Integer, ForeignKey("professors.id"))
    score = Column(Integer)

    user = relationship("User", backref="post_exams")
    course = relationship("Course")
    professor = relationship("Professor")
