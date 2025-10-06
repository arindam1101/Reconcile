# Reconcile/backend/app/database.py
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
# import os
from .config import settings

# 1. Configuration
# Ensure the URL is correctly read from the .env file
# Note: SQLAlchemy requires 'postgresql+asyncpg' for the async driver
DATABASE_URL = settings.DATABASE_URL("DATABASE_URL").replace("postgresql://", "postgresql+asyncpg://")

# 2. Database Engine
# The engine is the source of database connectivity
engine = create_async_engine(
    DATABASE_URL,
    echo=True  # Set to False in production for less logging
)

# 3. Session Maker
# An async session factory to create sessions bound to the engine
AsyncSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

# 4. Base Model
# Base class for all models/tables
Base = declarative_base()

# 5. Dependency for Session (used in FastAPI endpoints)
async def get_db():
    """Dependency that provides a database session."""
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()