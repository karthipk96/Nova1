from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from .base import Base

class Account(Base):
    __tablename__ = "accounts"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    type = Column(String, index=True)  # e.g., 'checking', 'savings'
    user_id = Column(Integer, ForeignKey("users.id"), index=True)

    user = relationship("User", back_populates="accounts")
