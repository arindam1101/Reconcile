# Reconcile/backend/app/services/auth_service.py

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from fastapi import HTTPException, status
from typing import Optional
import uuid

from ..models.user import User
from ..schemas.user_schema import UserCreate
from ..utils.security import get_password_hash, verify_password

async def get_user_by_email(db: AsyncSession, email: str) -> Optional[User]:
    """Retrieves a user by their email address."""
    result = await db.execute(
        select(User).where(User.email == email)
    )
    return result.scalars().first()

async def get_user_by_id(db: AsyncSession, user_id: uuid.UUID) -> Optional[User]:
    """Retrieves a user by their UUID."""
    result = await db.execute(
        select(User).where(User.id == user_id)
    )
    return result.scalars().first()

async def create_user(db: AsyncSession, user_in: UserCreate) -> User:
    """Hashes the password and creates a new user in the database."""
    
    # 1. Check for existing user
    if await get_user_by_email(db, user_in.email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Email already registered."
        )

    # 2. Hash the password
    hashed_password = get_password_hash(user_in.password)

    # 3. Create the user model instance
    db_user = User(
        email=user_in.email,
        hashed_password=hashed_password,
        full_name=user_in.full_name,
    )

    # 4. Add, commit, and refresh
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user) # Get the generated ID and timestamps
    
    return db_user

async def authenticate_user(db: AsyncSession, email: str, password: str) -> Optional[User]:
    """Authenticates a user by email and password."""
    user = await get_user_by_email(db, email)
    
    if not user or not verify_password(password, user.hashed_password):
        return None  # Authentication failed

    return user