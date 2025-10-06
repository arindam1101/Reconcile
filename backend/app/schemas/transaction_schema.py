# Reconcile/backend/app/schemas/transaction_schema.py

from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from decimal import Decimal
import uuid

class TransactionBase(BaseModel):
    transaction_date: datetime
    amount: Decimal
    transaction_type: str # DEBIT or CREDIT

class TransactionCreate(TransactionBase):
    # This schema might be used internally for processing
    account_id: uuid.UUID
    encrypted_data: dict # The raw JSON blob

class TransactionResponse(TransactionBase):
    id: uuid.UUID
    account_id: uuid.UUID
    
    # AI Processed fields
    description_decrypted: Optional[str]
    category: str
    is_transfer: bool
    ai_confidence: Decimal

    class Config:
        from_attributes = True
        json_encoders = {
            Decimal: lambda v: float(v),
        }