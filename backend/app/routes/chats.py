from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.chat import Chat
from app.models.message import Message
from app.schemas.chat import ChatCreate, ChatOut, MessageCreate, MessageOut

router = APIRouter(prefix="/chat", tags=["chats"])


@router.post("/create", response_model=ChatOut)
def create_chat(payload: ChatCreate, db: Session = Depends(get_db)) -> Chat:
    chat = Chat(**payload.model_dump())
    db.add(chat)
    db.commit()
    db.refresh(chat)
    return chat


@router.get("/{chat_id}", response_model=ChatOut)
def get_chat(chat_id: int, db: Session = Depends(get_db)) -> Chat:
    chat = db.get(Chat, chat_id)
    if not chat:
        raise HTTPException(status_code=404, detail="Chat not found")
    return chat


@router.post("/send", response_model=MessageOut)
def send_message(payload: MessageCreate, db: Session = Depends(get_db)) -> Message:
    chat = db.get(Chat, payload.chat_id)
    if not chat:
        raise HTTPException(status_code=404, detail="Chat not found")
    message = Message(**payload.model_dump())
    db.add(message)
    db.commit()
    db.refresh(message)
    return message
