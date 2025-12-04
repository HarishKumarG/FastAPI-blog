from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.schemas.user import UserRead

class CommentBase(BaseModel):
    content: str

    model_config = {"from_attributes": True}

class CommentCreate(CommentBase):
    pass

class CommentRead(CommentBase):
    id: int
    author: Optional[UserRead]
    created_at: Optional[datetime]
