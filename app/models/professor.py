from app.db import Base
from sqlalchemy import Column, Integer, String


class Professor(Base):
    __tablename__ = "professors"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, index=True)
    faculty = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    

class ProfessorCreate(BaseModel):
    name: str
    faculty: str
    email: str