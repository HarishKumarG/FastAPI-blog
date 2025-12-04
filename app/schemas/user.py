from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UserBase(BaseModel):
    email: str
    username: str

    # Pydantic v2 option to read from ORM attrs: from_attributes=True
    model_config = {"from_attributes": True}

class UserCreate(UserBase):
    password: str

class UserRead(UserBase):
    id: int
    is_active: bool
    created_at: Optional[datetime]
