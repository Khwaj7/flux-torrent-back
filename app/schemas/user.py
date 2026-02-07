from pydantic import BaseModel
from datetime import datetime


class UserBase(BaseModel):
    id: int
    username: str
    mail: str
    avatar: str
    created_at: datetime
    updated_at: datetime
    last_login_at: datetime
    is_mail_verified: bool
    is_active: bool


class UserCreate(UserBase):
    pass


class UserResponse(UserBase):
    id: int
    username: str
    mail: str
    avatar: str
    created_at: datetime
    updated_at: datetime
    last_login_at: datetime
    is_mail_verified: bool
    is_active: bool

    model_config = {"from_attributes": True}
