from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.crud.comment import create_comment, list_comments_for_post
from app.schemas.comment import CommentCreate, CommentRead
from app.deps import get_current_user

router = APIRouter(prefix="/api/comments", tags=["comments"])

@router.post("/posts/{post_id}", response_model=CommentRead)
def create_comment_endpoint(post_id: int, comment_in: CommentCreate, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    post = db.execute("SELECT id FROM posts WHERE id = :id", {"id": post_id}).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    c = create_comment(db=db, author_id=current_user.id, post_id=post_id, comment_in=comment_in)
    return c

@router.get("/posts/{post_id}", response_model=list[CommentRead])
def list_comments(post_id: int, db: Session = Depends(get_db)):
    return list_comments_for_post(db, post_id)
