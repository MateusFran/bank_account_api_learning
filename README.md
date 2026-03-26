# Bank System API - FastAPI

A simple bank system API built with FastAPI that simulates basic banking operations without authentication.

## Features

- Create bank accounts
- Check account balance
- Deposit money
- Withdraw money
- View transaction history

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the API

Start the server:
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

### Interactive Documentation
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## API Endpoints

### Create Account
**POST** `/accounts`
```json
{
  "account_id": "ACC001",
  "holder_name": "John Doe",
  "initial_balance": 1000.0
}
```

### Get Account Details
**GET** `/accounts/{account_id}`

### Check Balance
**GET** `/accounts/{account_id}/balance`

### Deposit Money
**POST** `/accounts/{account_id}/deposit`
```json
{
  "amount": 500.0
}
```

### Withdraw Money
**POST** `/accounts/{account_id}/withdraw`
```json
{
  "amount": 200.0
}
```

### Get Transaction History
**GET** `/accounts/{account_id}/transactions`

## Example Usage

### Using cURL

Create an account:
```bash
curl -X POST "http://localhost:8000/accounts" \
  -H "Content-Type: application/json" \
  -d '{
    "account_id": "ACC001",
    "holder_name": "John Doe",
    "initial_balance": 1000.0
  }'
```

Check balance:
```bash
curl "http://localhost:8000/accounts/ACC001/balance"
```

Deposit money:
```bash
curl -X POST "http://localhost:8000/accounts/ACC001/deposit" \
  -H "Content-Type: application/json" \
  -d '{"amount": 500.0}'
```

Withdraw money:
```bash
curl -X POST "http://localhost:8000/accounts/ACC001/withdraw" \
  -H "Content-Type: application/json" \
  -d '{"amount": 200.0}'
```

Get transaction history:
```bash
curl "http://localhost:8000/accounts/ACC001/transactions"
```

## Project Structure

```
bank_system_fastAPI/
├── controller/
│   └── account_controller.py
├── models/
│   └── transaction.py
├── schemas/
│   └── account.py
├── services/
│   ├── account_service.py
│   └── database.py
├── views/
│   └── account_view.py
├── main.py
├── bank.db
├── requirements.txt
└── README.md
```

## Notes

- Accounts and transactions are stored in SQLite (`bank.db`) and persist after restart
- No authentication is implemented
- Initial balance is optional (defaults to 0.0)
- All amounts must be positive
- Withdrawals cannot exceed the account balance
