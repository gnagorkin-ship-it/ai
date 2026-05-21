from fastapi import FastAPI

from app.database import Base, engine
from app.routes.auth import router as auth_router
from app.routes.chats import router as chat_router
from app.routes.posts import router as posts_router
from app.routes.users import router as users_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="ShadowTalk API", version="0.1.0")

app.include_router(auth_router)
app.include_router(posts_router)
app.include_router(chat_router)
app.include_router(users_router)


@app.get("/")
def root() -> dict[str, str]:
    return {"status": "ok", "service": "ShadowTalk API"}
