# Reconcile/backend/app/models/transaction.py

from sqlalchemy import Column, String, DateTime, func, ForeignKey, Numeric, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID, JSONB
from ..database import Base
import uuid

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    # Relationship to Account
    account_id = Column(UUID(as_uuid=True), ForeignKey("bank_accounts.id"), nullable=False, index=True)
    account = relationship("BankAccount", back_populates="transactions")

    # Core Data
    transaction_date = Column(DateTime, index=True, nullable=False)
    amount = Column(Numeric(12, 2), nullable=False)
    transaction_type = Column(String, nullable=False) # e.g., 'DEBIT', 'CREDIT'

    # Security: Raw encrypted data from Setu AA/FIP 
    # Stored as JSONB for flexibility and metadata query potential
    encrypted_data = Column(JSONB, nullable=False) 

    # AI Processed Fields
    description_decrypted = Column(String, index=True, nullable=True) # Decrypted for reporting/search
    category = Column(String, index=True, default="Uncategorized") # AI categorized result
    is_transfer = Column(Boolean, default=False) # AI-detected internal transfer
    ai_confidence = Column(Numeric(5, 4), default=0.0) # AI model confidence score

    # Metadata
    transaction_ref_id = Column(String, unique=True, nullable=True) # FIP provided unique ID

    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())