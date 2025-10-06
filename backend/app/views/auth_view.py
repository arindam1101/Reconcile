# Reconcile/backend/app/views/auth_view.py

from fastapi import APIRouter, Depends, status, HTTPException
from fastapi.security import OAuth2PasswordRequestForm # For standard login form data
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import timedelta

from ..schemas.user_schema import UserCreate, UserResponse, Token
from ..database import get_db
from ..services import auth_service # New Service Import
from ..utils.jwt_handler import create_access_token # New JWT Utility Import
from ..config import settings # Use settings for token expiry

router = APIRouter()

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register_user(
    user_data: UserCreate, 
    db: AsyncSession = Depends(get_db)
):
    """Registers a new user and creates an account."""
    
    # Calls the business logic service
    new_user = await auth_service.create_user(db, user_data)
    
    return new_user

@router.post("/token", response_model=Token)
async def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(), # Standard form for username/password
    db: AsyncSession = Depends(get_db)
):
    """Authenticates user and returns an access token."""
    
    # 1. Authenticate user
    user = await auth_service.authenticate_user(
        db, 
        email=form_data.username, # OAuth2 form uses 'username' for email
        password=form_data.password
    )
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # 2. Create JWT token
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"user_id": str(user.id)}, # Store the UUID as a string
        expires_delta=access_token_expires
    )
    
    # 3. Return the token
    return Token(access_token=access_token)