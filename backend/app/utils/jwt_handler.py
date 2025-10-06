# Reconcile/backend/app/utils/jwt_handler.py

from datetime import datetime, timedelta
from typing import Optional
from jose import jwt, JWTError
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession
import uuid

from ..config import settings
from ..schemas.user_schema import TokenData
# from ..services.auth_service import get_user_by_id # This service function will be needed later

# OAuth2 scheme for dependency injection in routes
oauth2_scheme = OAuth2PasswordBearer(tokenUrl=f"{settings.API_V1_STR}/auth/token")

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """Creates a JWT access token."""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire, "sub": "access"})
    
    # Use the secret key and algorithm from config
    encoded_jwt = jwt.encode(
        to_encode, 
        settings.SECRET_KEY, 
        algorithm=settings.ALGORITHM
    )
    return encoded_jwt

async def get_current_user_id(token: str = Depends(oauth2_scheme)) -> uuid.UUID:
    """
    Dependency to decode and validate the token, returning the User ID.
    If validation fails, raises a 401 Unauthorized exception.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        # Decode the token
        payload = jwt.decode(
            token, 
            settings.SECRET_KEY, 
            algorithms=[settings.ALGORITHM]
        )
        
        # Validate the structure and subject
        user_id_str: str = payload.get("user_id")
        if user_id_str is None:
            raise credentials_exception
        
        # Create a TokenData instance
        token_data = TokenData(user_id=uuid.UUID(user_id_str))
        
    except JWTError:
        raise credentials_exception
    
    if token_data.user_id is None:
        raise credentials_exception
        
    return token_data.user_id