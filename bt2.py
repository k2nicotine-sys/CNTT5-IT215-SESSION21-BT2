import jwt
from datetime import datetime, timezone, timedelta

SECRET_KEY = "hoanganh123"
ALG = "HS256"

def create_access_token(data: dict, expires_minutes: int) -> str:
    now = datetime.now(timezone.utc)

    payload = data.copy()
    payload["exp"] = now + timedelta(minutes=expires_minutes)
    return jwt.encode(payload, SECRET_KEY, ALG)


def decode_access_token(token: str) -> dict:
    payload = jwt.decode(token, SECRET_KEY,algorithms=[ALG])
    return payload


token = create_access_token(
    data={
        "sub": "student01@gmail.com",
        "user_id": 1,
        "role": "student"
    },
    expires_minutes=30
)

print(token)
print(decode_access_token(token))