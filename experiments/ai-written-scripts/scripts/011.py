# packages: pyjwt
# task: create and verify JWT tokens
from datetime import datetime, timedelta, timezone

import jwt

SECRET = "super-secret-key-at-least-32-bytes-long!!"


def create_token(user_id: str, minutes: int = 15) -> str:
    now = datetime.now(timezone.utc)
    payload = {
        "sub": user_id,
        "iat": now,
        "exp": now + timedelta(minutes=minutes),
        "aud": "my-api",
        "iss": "auth-server",
    }
    return jwt.encode(payload, SECRET, algorithm="HS256", headers={"kid": "key1"})


def verify(token: str) -> dict:
    return jwt.decode(token, SECRET, algorithms=["HS256"], audience="my-api", issuer="auth-server")


token = create_token("42")
print(token)
print(jwt.get_unverified_header(token))
print(verify(token))

try:
    verify(create_token("42", minutes=-1))
except jwt.ExpiredSignatureError as e:
    print("expired:", e)

try:
    verify(token[:-4] + "aaaa")
except jwt.InvalidTokenError as e:
    print("invalid:", e)
