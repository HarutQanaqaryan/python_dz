from fastapi import APIRouter

router = APIRouter(prefix="/posts", tags=["posts"])

@router.get("/{post_id}")
def get_post(post_id: int):
    ...

@router.post("/")
def create_post():
    ...

@router.put("/{post_id}")
def update_post(post_id: int):
    ...

@router.delete("/{post_id}")
def delete_post(post_id: int):
    ...