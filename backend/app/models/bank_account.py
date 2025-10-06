# Reconcile/backend/app/models/bank_account.py

from sqlalchemy import Column, String, DateTime, Boolean, func, ForeignKey, Numeric
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
from ..database import Base
import uuid

class BankAccount(Base):
    __tablename__ = "bank_accounts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    # Relationship to User
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True)
    user = relationship("User", back_populates="accounts")

    # AA Framework Fields
    fip_id = Column(String, nullable=True)     # Financial Information Provider ID (e.g., HDFC, SBI)
    aa_handle = Column(String, unique=True, nullable=False) # The unique ID provided by the AA (FIP's Account Ref)
    mask_number = Column(String, nullable=False) # Last 4 digits of the account number
    
    # Account Status
    is_active = Column(Boolean, default=True)
    consent_expiry_date = Column(DateTime, nullable=True) # Expiry of the last AA consent

    # Metadata
    account_type = Column(String, nullable=True) # e.g., 'Savings', 'Current'
    current_balance = Column(Numeric(12, 2), default=0.00)

    # Relationships
    transactions = relationship("Transaction", back_populates="account")

    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())