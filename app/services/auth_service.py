from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models.user import User
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)

from app.cache.redis_client import redis_client


async def register_user(db: AsyncSession, email: str, password: str):

    hashed = hash_password(password)

    user = User(
        email=email,
        password_hash=hashed
    )

    db.add(user)

    await db.commit()

    await db.refresh(user)

    return user


async def login_user(db: AsyncSession, email: str, password: str):

    result = await db.execute(
        select(User).where(User.email == email)
    )

    user = result.scalar_one_or_none()

    if not user:
        return None

    if not verify_password(password, user.password_hash):
        return None

    access_token = create_access_token(
        {"sub": str(user.id)}
    )

    refresh_token = create_access_token(
        {"sub": str(user.id)},
        minutes=10080
    )

    await redis_client.setex(
        f"refresh:{refresh_token}",
        604800,
        str(user.id)
    )

    return access_token, refresh_token