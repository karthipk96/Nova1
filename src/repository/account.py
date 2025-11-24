from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from src.models.account import Account
from src.schemas.account import AccountCreate

async def create_account(db: AsyncSession, account: AccountCreate):
    db_account = Account(name=account.name, type=account.type, user_id=account.user_id)
    db.add(db_account)
    await db.commit()
    await db.refresh(db_account)
    return db_account

async def get_account(db: AsyncSession, account_id: int):
    result = await db.execute(select(Account).where(Account.id == account_id))
    return result.scalar_one_or_none()

async def get_accounts_by_user(db: AsyncSession, user_id: int):
    result = await db.execute(select(Account).where(Account.user_id == user_id))
    return result.scalars().all()
