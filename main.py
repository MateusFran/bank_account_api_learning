from contextlib import asynccontextmanager

from fastapi import FastAPI

from services.database import init_db
from views.account_view import router as account_router


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="Bank System API",
    description="A simple bank system API",
    lifespan=lifespan,
)

app.include_router(account_router)


@app.get("/")
def root():
    return {
        "message": "Bank System API",
        "version": "1.0.0",
        "description": "A simple bank system API with deposit, withdraw, and balance checking",
        "database": "bank.db",
    }
