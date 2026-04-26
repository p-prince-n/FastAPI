from pydantic import BaseModel, EmailStr, model_validator
from typing import Optional
from datetime import datetime



class CreateUser(BaseModel):
    firstName:str
    lastName: str
    email: EmailStr
    username:str
    password:str
    
    
class OutUser(BaseModel):
    id: int
    firstName:str
    lastName: str
    email: EmailStr
    username:str
    online:bool
    created_at: datetime
    class Config:
        orm_mode=True
    
    
class Login(BaseModel):
    email: Optional[EmailStr]=None
    username:Optional[str]=None
    password:str
    @model_validator(mode="after")
    def check_username_and_email(self):
        if not self.email and not self.username:
            raise ValueError("Either Email or Username is required")
        return self