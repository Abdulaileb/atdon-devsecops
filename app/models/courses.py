from app.db import Base
from sqlalchemy import Column, Integer, String


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, index=True)
    description = Column(String, index=True)

class CourseCreate(BaseModel):
    name: str
    description: str