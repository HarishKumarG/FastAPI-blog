from sqlalchemy.orm import Session
from app.models.post import Post
from app.schemas.post import PostCreate
from typing import List, Optional

def create_post(db: Session, author_id: int, post_in: PostCreate, slug: str, cover_image: Optional[str] = None):
    p = Post(title=post_in.title, body=post_in.body, author_id=author_id, slug=slug, cover_image=cover_image)
    db.add(p)
    db.commit()
    db.refresh(p)
    return p

def get_post(db: Session, post_id: int):
    return db.query(Post).filter(Post.id == post_id).first()

def list_posts(db: Session, limit: int = 10, offset: int = 0, search: Optional[str] = None):
    q = db.query(Post).order_by(Post.created_at.desc()).limit(limit).offset(offset)
    if search:
        q = q.filter(Post.title.ilike(f"%{search}%"))
    return q.all()
