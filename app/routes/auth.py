from fastapi import APIRouter, Depends
from app.schemas.user import RegisterRequest, LoginRequest
from app.services.auth_service import register_user, login_user
from app.middleware.auth import get_current_user, require_admin
from app.db.crud import get_user_by_id, get_all_users, delete_user

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register")
def register(body: RegisterRequest):
    return register_user(body.name, body.email, body.password)


@router.post("/login")
def login(body: LoginRequest):
    return login_user(body.email, body.password)


@router.get("/me")
def me(current_user: dict = Depends(get_current_user)):
    user = get_user_by_id(current_user["user_id"])
    if not user:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.get("/users")
def list_users(current_user: dict = Depends(require_admin)):
    return get_all_users()


@router.delete("/users/{user_id}")
def remove_user(user_id: int, current_user: dict = Depends(require_admin)):
    from fastapi import HTTPException
    if not delete_user(user_id):
        raise HTTPException(status_code=404, detail="User not found")
    return {"detail": "User deleted"}
