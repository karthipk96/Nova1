from src.schemas.user import UserCreate, UserRead
from src.repository.user import create_user, get_user
from sqlalchemy.ext.asyncio import AsyncSession

class UserService:
    async def create_user(self, db: AsyncSession, user_data: UserCreate) -> UserRead:
        db_user = await create_user(db, user_data)
        return UserRead.model_validate(db_user)
    
    async def get_user_by_id(self, db: AsyncSession, user_id: int) -> UserRead:
        db_user = await get_user(db, user_id)
        if not db_user:
            return None
        return UserRead.model_validate(db_user)

user_service = UserService()
