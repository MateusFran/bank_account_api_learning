from datetime import datetime

from models.transaction import TransactionType
from services.database import get_connection


class DuplicateAccountError(Exception):
    pass


class AccountNotFoundError(Exception):
    pass


class InsufficientFundsError(Exception):
    pass


def _account_exists(account_id: str) -> bool:
    with get_connection() as conn:
        row = conn.execute(
            "SELECT 1 FROM accounts WHERE account_id = ?", (account_id,)
        ).fetchone()
        return row is not None


def create_account(account_id: str, holder_name: str, initial_balance: float) -> None:
    if _account_exists(account_id):
        raise DuplicateAccountError("Account already exists")

    with get_connection() as conn:
        conn.execute(
            "INSERT INTO accounts (account_id, holder_name, balance) VALUES (?, ?, ?)",
            (account_id, holder_name, initial_balance),
        )

        if initial_balance > 0:
            conn.execute(
                """
                INSERT INTO transactions (account_id, type, amount, timestamp, balance_after)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    account_id,
                    TransactionType.DEPOSIT.value,
                    initial_balance,
                    datetime.now().isoformat(),
                    initial_balance,
                ),
            )


def get_account(account_id: str) -> dict:
    with get_connection() as conn:
        account_row = conn.execute(
            "SELECT account_id, holder_name, balance FROM accounts WHERE account_id = ?",
            (account_id,),
        ).fetchone()

        if account_row is None:
            raise AccountNotFoundError("Account not found")

        transaction_rows = conn.execute(
            """
            SELECT type, amount, timestamp, balance_after
            FROM transactions
            WHERE account_id = ?
            ORDER BY id ASC
            """,
            (account_id,),
        ).fetchall()

    return {
        "account_id": account_row["account_id"],
        "holder_name": account_row["holder_name"],
        "balance": account_row["balance"],
        "transactions": [dict(row) for row in transaction_rows],
    }


def get_balance(account_id: str) -> dict:
    with get_connection() as conn:
        row = conn.execute(
            "SELECT account_id, holder_name, balance FROM accounts WHERE account_id = ?",
            (account_id,),
        ).fetchone()

    if row is None:
        raise AccountNotFoundError("Account not found")

    return {
        "account_id": row["account_id"],
        "holder_name": row["holder_name"],
        "balance": row["balance"],
    }


def deposit(account_id: str, amount: float) -> float:
    with get_connection() as conn:
        row = conn.execute(
            "SELECT balance FROM accounts WHERE account_id = ?", (account_id,)
        ).fetchone()

        if row is None:
            raise AccountNotFoundError("Account not found")

        new_balance = row["balance"] + amount

        conn.execute(
            "UPDATE accounts SET balance = ? WHERE account_id = ?",
            (new_balance, account_id),
        )
        conn.execute(
            """
            INSERT INTO transactions (account_id, type, amount, timestamp, balance_after)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                account_id,
                TransactionType.DEPOSIT.value,
                amount,
                datetime.now().isoformat(),
                new_balance,
            ),
        )

    return new_balance


def withdraw(account_id: str, amount: float) -> float:
    with get_connection() as conn:
        row = conn.execute(
            "SELECT balance FROM accounts WHERE account_id = ?", (account_id,)
        ).fetchone()

        if row is None:
            raise AccountNotFoundError("Account not found")

        if row["balance"] < amount:
            raise InsufficientFundsError("Insufficient funds")

        new_balance = row["balance"] - amount

        conn.execute(
            "UPDATE accounts SET balance = ? WHERE account_id = ?",
            (new_balance, account_id),
        )
        conn.execute(
            """
            INSERT INTO transactions (account_id, type, amount, timestamp, balance_after)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                account_id,
                TransactionType.WITHDRAW.value,
                amount,
                datetime.now().isoformat(),
                new_balance,
            ),
        )

    return new_balance


def get_transactions(account_id: str) -> list[dict]:
    with get_connection() as conn:
        account_row = conn.execute(
            "SELECT 1 FROM accounts WHERE account_id = ?", (account_id,)
        ).fetchone()

        if account_row is None:
            raise AccountNotFoundError("Account not found")

        rows = conn.execute(
            """
            SELECT type, amount, timestamp, balance_after
            FROM transactions
            WHERE account_id = ?
            ORDER BY id ASC
            """,
            (account_id,),
        ).fetchall()

    return [dict(row) for row in rows]
