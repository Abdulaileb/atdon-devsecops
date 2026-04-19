from fastapi import FastAPI
from pydantic import BaseModel, ValidationError, field_validator

class User_Registration(BaseModel):
    id: int
    name: str
    company: str
    city: str
    description: str = None
    email: str


    def create_user(self):
        return f"User {self.name} with email {self.email} has been created."

    @field_validator("email")
    def email_must_be_valid(cls, v):
        if "@" not in v:
            raise ValueError("Invalid email address")
        return v

# Create an instance of the FastAPI class
app = FastAPI(
    title="My FastAPI Application",
    description="This is a simple FastAPI application with metadata and server information.",
    version="1.0.0",
    servers=[
        {"url": "http://localhost:1000", "description": "Local development server"},
        {"url": "https://192.168.56.1:1000", "description": "Production server"}
         ]

)
# Define a route for the root endpoint
@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}

@app.post("/register")
def register(user: User_Registration):
    try:
        user_data = user.model_dump()
        return {"message": f"User {user.name} with email {user.email} has been created."}
    except ValidationError as e:
        return {"error": str(e)}
    



# @app.post("/register")
# def register():
    
#     return {"message": "User registered successfully!"}