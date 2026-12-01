from fastapi import APIRouter, Path, status
from pydantic import BaseModel, Field

router = APIRouter(prefix="/posts", tags=["posts"])

# ---------- Модели ----------
class PostCreate(BaseModel):
    content: str = Field(..., min_length=1, max_length=1000)

class PostUpdate(BaseModel):
    content: str = Field(..., min_length=1, max_length=1000)

class PostOut(BaseModel):
    id: int
    content: str

# ---------- Роуты ----------
@router.get(
    "/{post_id}",
    response_model=PostOut,
    summary="Получить пост по ID",
    description="Возвращает пост по его идентификатору. Если пост не найден — 404.",
)
def get_post(post_id: int = Path(..., ge=1)):
    ...

@router.post(
    "/",
    response_model=PostOut,
    status_code=status.HTTP_201_CREATED,
    summary="Создать пост",
    description="Создаёт новый пост с переданным содержимым и возвращает его с присвоенным ID.",
)
def create_post(post: PostCreate):
    ...

@router.put(
    "/{post_id}",
    response_model=PostOut,
    summary="Обновить пост",
    description="Полностью обновляет содержимое поста по ID. Если пост не найден — 404.",
)
def update_post(post_id: int = Path(..., ge=1), post: PostUpdate = ...):
    ...

@router.delete(
    "/{post_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Удалить пост",
    description="Удаляет пост по ID. Возвращает 204 без тела ответа.",
)
def delete_post(post_id: int = Path(..., ge=1)):
    ...