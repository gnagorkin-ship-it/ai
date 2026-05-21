from pydantic import BaseModel

from app.schemas.common import Timestamped


class PostCreate(BaseModel):
    author_id: int
    content: str
    mood: str | None = None
    tags: str | None = None
    image: str | None = None


class PostOut(Timestamped):
    author_id: int
    content: str
    mood: str | None = None
    tags: str | None = None
    image: str | None = None
    likes_count: int
