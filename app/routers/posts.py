from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.crud.post import create_post, list_posts, get_post
from app.schemas.post import PostCreate, PostRead
from app.deps import get_current_user
from app.core.config import settings
import os
from uuid import uuid4
from slugify import slugify  # you may need python-slugify package

router = APIRouter(prefix="/api/posts", tags=["posts"])

@router.post("/", response_model=PostRead)
def create_post_endpoint(
    title: str = Form(...),
    body: str = Form(...),
    file: UploadFile | None = File(None),
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
):
    """Create a post; supports an optional file upload for cover image."""
    slug = slugify(title) + "-" + str(uuid4())[:8]
    filename = None
    if file:
        os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
        ext = os.path.splitext(file.filename)[1]
        filename = f"{uuid4().hex}{ext}"
        dest = os.path.join(settings.UPLOAD_DIR, filename)
        contents = file.file.read()
        with open(dest, "wb") as f:
            f.write(contents)
    post = create_post(db=db, author_id=current_user.id, post_in=PostCreate(title=title, body=body), slug=slug, cover_image=filename)
    return post

@router.get("/", response_model=list[PostRead])
def list_posts_endpoint(limit: int = 10, offset: int = 0, search: str | None = None, db: Session = Depends(get_db)):
    posts = list_posts(db, limit=limit, offset=offset, search=search)
    return posts

@router.get("/{post_id}", response_model=PostRead)
def get_post_endpoint(post_id: int, db: Session = Depends(get_db)):
    p = get_post(db, post_id)
    if not p:
        raise HTTPException(status_code=404, detail="Post not found")
    return p
