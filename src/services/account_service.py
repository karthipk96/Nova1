from src.schemas.account import AccountCreate, AccountRead
from src.repository.account import create_account, get_account, get_accounts_by_user
from sqlalchemy.ext.asyncio import AsyncSession

class AccountService:
    async def create_account(self, db: AsyncSession, account_data: AccountCreate) -> AccountRead:
        db_account = await create_account(db, account_data)
        return AccountRead.model_validate(db_account)
    
    async def get_account_by_id(self, db: AsyncSession, account_id: int) -> AccountRead:
        db_account = await get_account(db, account_id)
        if not db_account:
            return None
        return AccountRead.model_validate(db_account)
    
    async def get_accounts_by_user_id(self, db: AsyncSession, user_id: int) -> list[AccountRead]:
        db_accounts = await get_accounts_by_user(db, user_id)
        return [AccountRead.model_validate(acc) for acc in db_accounts]

account_service = AccountService()
