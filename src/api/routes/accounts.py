from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from src.schemas.account import AccountCreate, AccountRead
from src.services.account_service import account_service
from src.repository.database import SessionLocal

router = APIRouter(prefix="/accounts", tags=["accounts"])

async def get_db():
    async with SessionLocal() as session:
        yield session

@router.post("/", response_model=AccountRead)
async def create_account(account: AccountCreate, db: AsyncSession = Depends(get_db)):
    return await account_service.create_account(db, account)

@router.get("/{account_id}", response_model=AccountRead)
async def get_account(account_id: int, db: AsyncSession = Depends(get_db)):
    account = await account_service.get_account_by_id(db, account_id)
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")
    return account

@router.get("/user/{user_id}", response_model=list[AccountRead])
async def get_accounts_by_user(user_id: int, db: AsyncSession = Depends(get_db)):
    return await account_service.get_accounts_by_user_id(db, user_id)
