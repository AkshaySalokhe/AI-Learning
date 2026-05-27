from fastapi import FastAPI
from app.database import engine
import app.models as models

from app.schemas import UserCreate
from app.database import SessionLocal
from app.models import User

from app.auth import hash_password

from app.schemas import UserLogin
from app.auth import verify_password
from app.jwt_handler import create_access_token

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

@app.get("/")
def home():

    return {
        "message": "AI Backend Running"
    }

@app.post("/signup")
def signup(user: UserCreate):

    db = SessionLocal()

    new_user = User(
        name=user.name,
        email=user.email,
        password=hash_password(user.password)
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return {
        "message": "User created successfully",
        "user": {
            "id": new_user.id,
            "name": new_user.name,
            "email": new_user.email
        }
    }

@app.post("/login")
def login(user: UserLogin):

    db = SessionLocal()

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not existing_user:

        return {
            "error": "Invalid email"
        }

    if not verify_password(
        user.password,
        existing_user.password
    ):

        return {
            "error": "Invalid password"
        }

    access_token = create_access_token(
        data={
            "sub": existing_user.email
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }