from pydantic import BaseModel

from app.schemas.common import Timestamped


class LoginInput(BaseModel):
    telegram_id: str
    username: str | None = None
    first_name: str | None = None


class UserOut(Timestamped):
    telegram_id: str
    nickname: str
    bio: str | None = None
    avatar: str | None = None
    mood: str | None = None
