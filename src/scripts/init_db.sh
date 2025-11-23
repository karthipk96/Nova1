#!/bin/bash

# Create database tables
python -c "
from sqlalchemy import create_engine
from models.user import Base
from configs.settings import settings

# Use synchronous engine for table creation
sync_url = settings.SQLALCHEMY_DATABASE_URL.replace('postgresql+asyncpg://', 'postgresql://')
engine = create_engine(sync_url)
Base.metadata.create_all(bind=engine)
print('Database tables created successfully!')
"
