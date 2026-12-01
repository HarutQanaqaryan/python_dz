from fastapi import FastAPI
from app.routes.posts import router as posts_router

app = FastAPI()
app.include_router(posts_router)

@app.get("/")
def root():
    ...