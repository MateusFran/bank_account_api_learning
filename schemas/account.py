from datetime import datetime

from pydantic import BaseModel, Field

from models.transaction import TransactionType


class Transaction(BaseModel):
    type: TransactionType
    amount: float
    timestamp: datetime
    balance_after: float


class Account(BaseModel):
    account_id: str
    holder_name: str
    balance: float
    transactions: list[Transaction] = Field(default_factory=list)


class CreateAccountRequest(BaseModel):
    account_id: str
    holder_name: str
    initial_balance: float = 0.0


class DepositRequest(BaseModel):
    amount: float


class WithdrawRequest(BaseModel):
    amount: float


class BalanceResponse(BaseModel):
    account_id: str
    holder_name: str
    balance: float


class TransactionResponse(BaseModel):
    success: bool
    message: str
    balance: float
