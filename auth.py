from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel

from database import SessionLocal
from models import User
from utils import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token,
    decode_token
)

router = APIRouter()

# -------------------------
# Pydantic Schemas (IMPORTANT)
# -------------------------

class SignupRequest(BaseModel):
    name: str
    email: str
    password: str

class LoginRequest(BaseModel):
    email: str
    password: str

class RefreshRequest(BaseModel):
    refresh_token: str


# -------------------------
# DB dependency
# -------------------------

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# -------------------------
# SIGNUP
# -------------------------

@router.post("/signup")
def signup(request: SignupRequest, db: Session = Depends(get_db)):

    user_exists = db.query(User).filter(User.email == request.email).first()

    if user_exists:
        raise HTTPException(status_code=400, detail="User already exists")

    new_user = User(
        name=request.name,
        email=request.email,
        password=hash_password(request.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message": "User created successfully"}


# -------------------------
# LOGIN
# -------------------------

@router.post("/login")
def login(request: LoginRequest, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.email == request.email).first()

    if not user:
        raise HTTPException(status_code=400, detail="User not found")

    if not verify_password(request.password, user.password):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    payload = {
        "user_id": user.id,
        "email": user.email
    }

    access_token = create_access_token(payload)
    refresh_token = create_refresh_token(payload)

    return {
        "message": "Login successful",
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "name": user.name,
            "email": user.email
        }
    }


# -------------------------
# REFRESH TOKEN
# -------------------------

@router.post("/refresh")
def refresh(request: RefreshRequest):

    try:
        payload = decode_token(request.refresh_token)

        if payload.get("type") != "refresh":
            raise HTTPException(status_code=401, detail="Invalid token type")

        new_access_token = create_access_token({
            "user_id": payload["user_id"],
            "email": payload["email"]
        })

        return {"access_token": new_access_token}

    except Exception:
        raise HTTPException(status_code=401, detail="Invalid or expired refresh token")