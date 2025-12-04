from sqlalchemy.orm import Session
from app.models.comment import Comment
from app.schemas.comment import CommentCreate

def create_comment(db: Session, author_id: int, post_id: int, comment_in: CommentCreate):
    c = Comment(content=comment_in.content, author_id=author_id, post_id=post_id)
    db.add(c)
    db.commit()
    db.refresh(c)
    return c

def list_comments_for_post(db: Session, post_id: int):
    return db.query(Comment).filter(Comment.post_id == post_id).order_by(Comment.created_at.asc()).all()
