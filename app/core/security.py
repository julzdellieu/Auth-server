from passlib.context import CryptContext
from jose import jwt
import os
from datetime import datetime, timedelta

pwd_context = CryptContext(
    schemes=["argon2"],
    deprecated="auto"
)

SECRET = os.getenv("JWT_SECRET")
ALGORITHM = os.getenv("JWT_ALGORITHM")


def hash_password(password: str):

    return pwd_context.hash(password)


def verify_password(password: str, hashed: str):

    return pwd_context.verify(password, hashed)


def create_access_token(data: dict, minutes: int = 15):

    expire = datetime.utcnow() + timedelta(minutes=minutes)

    payload = data.copy()
    payload.update({"exp": expire})

    return jwt.encode(payload, SECRET, algorithm=ALGORITHM)