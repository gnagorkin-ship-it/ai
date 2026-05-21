# ShadowTalk MVP

MVP skeleton for anonymous social platform in Telegram.

## Backend
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Bot
```bash
cd backend
python -m app.services.bot
```

## API endpoints
- `POST /auth/login`
- `GET /posts`
- `POST /posts/create`
- `GET /posts/{id}`
- `DELETE /posts/{id}`
- `POST /chat/create`
- `GET /chat/{id}`
- `POST /chat/send`
- `GET /user/me?user_id=...`
- `GET /user/{id}`
