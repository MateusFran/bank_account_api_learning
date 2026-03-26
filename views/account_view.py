from fastapi import APIRouter

from controller.account_controller import (
    create_account,
    deposit,
    get_account,
    get_balance,
    get_transactions,
    withdraw,
)
from schemas.account import (
    Account,
    BalanceResponse,
    CreateAccountRequest,
    DepositRequest,
    Transaction,
    TransactionResponse,
    WithdrawRequest,
)

router = APIRouter(prefix="/accounts", tags=["accounts"])


@router.post("", response_model=Account)
def create_account_view(request: CreateAccountRequest):
    return create_account(request)


@router.get("/{account_id}", response_model=Account)
def get_account_view(account_id: str):
    return get_account(account_id)


@router.get("/{account_id}/balance", response_model=BalanceResponse)
def get_balance_view(account_id: str):
    return get_balance(account_id)


@router.post("/{account_id}/deposit", response_model=TransactionResponse)
def deposit_view(account_id: str, request: DepositRequest):
    return deposit(account_id, request)


@router.post("/{account_id}/withdraw", response_model=TransactionResponse)
def withdraw_view(account_id: str, request: WithdrawRequest):
    return withdraw(account_id, request)


@router.get("/{account_id}/transactions", response_model=list[Transaction])
def get_transactions_view(account_id: str):
    return get_transactions(account_id)
