from pydantic import BaseModel
from datetime import datetime
from .user_scheme import OutUser
from typing import Optional

class CreatePost(BaseModel):
    title:str
    content:str
    
class UpdatePost(BaseModel):
    title: Optional[str]=None
    content: Optional[str]=None
    
class PostOut(BaseModel):
    id:int
    title:str
    content:str
    user_id:int
    owner: OutUser
    created_at:datetime