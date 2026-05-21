from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.schemas.user import LoginInput, UserOut
from app.utils.nickname import generate_nickname

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=UserOut)
def login(payload: LoginInput, db: Session = Depends(get_db)) -> User:
    user = db.query(User).filter(User.telegram_id == payload.telegram_id).first()
    if user:
        return user

    nickname = generate_nickname()
    while db.query(User).filter(User.nickname == nickname).first():
        nickname = generate_nickname()

    user = User(telegram_id=payload.telegram_id, nickname=nickname)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
