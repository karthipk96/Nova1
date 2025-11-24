from pydantic import BaseModel

class AccountCreate(BaseModel):
    name: str
    type: str
    user_id: int

class AccountRead(BaseModel):
    id: int
    name: str
    type: str
    user_id: int

    model_config = {"from_attributes": True}
