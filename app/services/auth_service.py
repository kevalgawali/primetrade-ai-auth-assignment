from fastapi import HTTPException
from app.core.security import hash_password, verify_password, create_access_token
from app.db.crud import create_user, get_user_by_email


def register_user(name: str, email: str, password: str) -> dict:
    existing = get_user_by_email(email)
    if existing:
        raise HTTPException(status_code=409, detail="Email already registered")
    hashed = hash_password(password)
    user = create_user(name, email, hashed)
    token = create_access_token({"user_id": user["id"], "role": user["role"]})
    return {"user": user, "access_token": token, "token_type": "bearer"}


def login_user(email: str, password: str) -> dict:
    user = get_user_by_email(email)
    if not user or not verify_password(password, user["password"]):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    token = create_access_token({"user_id": user["id"], "role": user["role"]})
    return {
        "user": {k: v for k, v in user.items() if k != "password"},
        "access_token": token,
        "token_type": "bearer",
    }
