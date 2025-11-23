from sqlalchemy import create_engine
from src.models.user import Base
from src.configs.settings import settings
import asyncio
from sqlalchemy.ext.asyncio import create_async_engine

async def create_tables():
    """Create database tables asynchronously"""
    engine = create_async_engine(settings.SQLALCHEMY_DATABASE_URL, echo=True)
    
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    await engine.dispose()
    print("✅ Database tables created successfully!")

if __name__ == "__main__":
    asyncio.run(create_tables())
