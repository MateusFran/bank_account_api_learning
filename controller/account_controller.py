from fastapi import HTTPException

from schemas.account import (
    Account,
    BalanceResponse,
    CreateAccountRequest,
    DepositRequest,
    Transaction,
    TransactionResponse,
    WithdrawRequest,
)
from services.account_service import (
    AccountNotFoundError,
    DuplicateAccountError,
    InsufficientFundsError,
    create_account as create_account_service,
    deposit as deposit_service,
    get_account as get_account_service,
    get_balance as get_balance_service,
    get_transactions as get_transactions_service,
    withdraw as withdraw_service,
)


def create_account(request: CreateAccountRequest) -> Account:
    if request.initial_balance < 0:
        raise HTTPException(status_code=400, detail="Initial balance cannot be negative")

    try:
        create_account_service(
            account_id=request.account_id,
            holder_name=request.holder_name,
            initial_balance=request.initial_balance,
        )
    except DuplicateAccountError as exc:
        raise HTTPException(status_code=400, detail="Account already exists") from exc

    account = get_account_service(request.account_id)
    return Account(**account)


def get_account(account_id: str) -> Account:
    try:
        account = get_account_service(account_id)
    except AccountNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Account not found") from exc

    return Account(**account)


def get_balance(account_id: str) -> BalanceResponse:
    try:
        balance = get_balance_service(account_id)
    except AccountNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Account not found") from exc

    return BalanceResponse(**balance)


def deposit(account_id: str, request: DepositRequest) -> TransactionResponse:
    if request.amount <= 0:
        raise HTTPException(status_code=400, detail="Deposit amount must be positive")

    try:
        balance = deposit_service(account_id, request.amount)
    except AccountNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Account not found") from exc

    return TransactionResponse(
        success=True,
        message=f"Successfully deposited ${request.amount:.2f}",
        balance=balance,
    )


def withdraw(account_id: str, request: WithdrawRequest) -> TransactionResponse:
    if request.amount <= 0:
        raise HTTPException(status_code=400, detail="Withdrawal amount must be positive")

    try:
        balance = withdraw_service(account_id, request.amount)
    except AccountNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Account not found") from exc
    except InsufficientFundsError as exc:
        raise HTTPException(status_code=400, detail="Insufficient funds") from exc

    return TransactionResponse(
        success=True,
        message=f"Successfully withdrew ${request.amount:.2f}",
        balance=balance,
    )


def get_transactions(account_id: str) -> list[Transaction]:
    try:
        transactions = get_transactions_service(account_id)
    except AccountNotFoundError as exc:
        raise HTTPException(status_code=404, detail="Account not found") from exc

    return [Transaction(**transaction) for transaction in transactions]
