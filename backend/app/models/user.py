# Reconcile/backend/app/models/user.py

from sqlalchemy import Column, Integer, String, DateTime, Boolean, func
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
from ..database import Base  # <-- FIX: Correct relative import
import uuid

class User(Base):
    __tablename__ = "users"

    # Primary Key 
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    # Authentication fields
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)

    # Metadata
    full_name = Column(String, nullable=True)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    # Relationships 
    accounts = relationship("BankAccount", back_populates="user") # Assuming you added this relationship

    def __repr__(self):
        return f"<User id={self.id} email={self.email}>"