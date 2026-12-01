from fastapi import APIRouter, Path
from pydantic import BaseModel, Field

router = APIRouter(prefix="/posts", tags=["posts"])

# Модели
class PostCreate(BaseModel):
    content: str = Field(..., min_length=1, max_length=1000)

class PostUpdate(BaseModel):
    content: str = Field(..., min_length=1, max_length=1000)

# Роуты
@router.get("/{post_id}")
def get_post(post_id: int = Path(..., ge=1)):
    ...

@router.post("/")
def create_post(post: PostCreate):
    ...

@router.put("/{post_id}")
def update_post(post_id: int = Path(..., ge=1), post: PostUpdate = ...):
    ...

@router.delete("/{post_id}")
def delete_post(post_id: int = Path(..., ge=1)):
    ...