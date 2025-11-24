#!/bin/bash

# Create database tables
/Users/karthik/projects/nova1/.venv/bin/python -c "
import sys
sys.path.insert(0, 'src')
from sqlalchemy import create_engine
from models.base import Base
from models.user import User
from models.account import Account
from configs.settings import settings

print('Tables before create_all:', list(Base.metadata.tables.keys()))
# Use synchronous engine for table creation
sync_url = settings.sqlalchemy_database_url.replace('postgresql+asyncpg://', 'postgresql://')
engine = create_engine(sync_url)
Base.metadata.create_all(bind=engine)
print('Tables created:', list(Base.metadata.tables.keys()))
print('Database tables created successfully!')
"
