from datetime import datetime
from fastapi import APIRouter, HTTPException

from app.schemas.user import UserResponse, UserCreate

router = APIRouter(prefix="/users", tags=["user"])

fake_db: list[dict] = [
    {
        "id": 1,
        "username": "Khwaja",
        "mail": "khwaja@mail.com",
        "avatar": "http://url",
        "created_at": datetime(2020, 1, 1),
        "updated_at": datetime(2020, 1, 1),
        "last_login_at": datetime(2020, 1, 1),
        "is_mail_verified": False,
        "is_active": False,
    }
]

@router.get("/", response_model=list[UserResponse])
async def list_users():
    results = fake_db.copy()

    return results

@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: int):
    user = next((user for user in fake_db if user["id"] == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.post("/", response_model=UserResponse, status_code=201)
async def create_user(user: UserCreate):
    if any(t["username"] == user.username for t in fake_db):
        raise HTTPException(status_code=400, detail="User already exists")

    new_user = {
        "id": max(t["id"] for t in fake_db) + 1 if fake_db else 1,
        **user.model_dump(),
        "created_at": datetime.now(),
        "updated_at": datetime.now(),
        "last_login_at": datetime.now(),
        "is_mail_verified": False,
        "is_active": True,
    }

    fake_db.append(new_user)
    return new_user