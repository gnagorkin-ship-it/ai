from pydantic import BaseModel

from app.schemas.common import Timestamped


class ChatCreate(BaseModel):
    user1_id: int
    user2_id: int


class ChatOut(Timestamped):
    user1_id: int
    user2_id: int
    revealed: bool


class MessageCreate(BaseModel):
    chat_id: int
    sender_id: int
    content: str
    message_type: str = "text"


class MessageOut(Timestamped):
    chat_id: int
    sender_id: int
    content: str
    message_type: str
