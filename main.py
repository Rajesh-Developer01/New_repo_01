from fastapi import FastAPI
from pydantic import BaseModel

# create FastAPI app
app = FastAPI()

# data model (validation)
class User(BaseModel):
    name: str
    email: str

# GET API
@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}

# GET user by id
@app.get("/user/{user_id}")
def get_user(user_id: int):
    return {
        "user_id": user_id,
        "status": "active"
    }

# POST API (create user)
@app.post("/user")
def create_user(user: User):
    return {
        "message": "User created successfully",
        "data": user
    }
