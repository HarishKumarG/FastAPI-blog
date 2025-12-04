from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.schemas.user import UserRead

class PostBase(BaseModel):
    title: str
    body: str

    model_config = {"from_attributes": True}

class PostCreate(PostBase):
    pass

class PostRead(PostBase):
    id: int
    slug: Optional[str]
    cover_image: Optional[str]
    author: Optional[UserRead]
    created_at: Optional[datetime]
