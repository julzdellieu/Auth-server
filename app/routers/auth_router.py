from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import get_db
from app.services.auth_service import register_user, login_user
from app.schemas.auth_schema import RegisterRequest, LoginRequest


router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)


@router.post("/register")
async def register(data: RegisterRequest, db: AsyncSession = Depends(get_db)):

    user = await register_user(
        db,
        data.email,
        data.password
    )

    return {"id": str(user.id)}


@router.post("/login")
async def login(data: LoginRequest, db: AsyncSession = Depends(get_db)):

    tokens = await login_user(
        db,
        data.email,
        data.password
    )

    if not tokens:
        return {"error": "invalid credentials"}

    access, refresh = tokens

    return {
        "access_token": access,
        "refresh_token": refresh
    }