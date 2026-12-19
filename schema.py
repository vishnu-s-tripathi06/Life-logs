#schema.py
from datetime import datetime,UTC
from pydantic import BaseModel,ConfigDict,Field,EmailStr


class UserBase(BaseModel):
    username: str = Field(...,min_lenth=1,max_length=100)
    email: str = Field(...,max_length=120)

class UserCreate(BaseModel):
    pass
class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int 
    image_file:str|None
    image_path: str


class PostBase(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1)
    
    
class PostCreate(PostBase):
    user_id:int #temporary

class PostResponse(PostBase):
    model_config = ConfigDict(from_attributes=True)
    user_id:int
    date_posted: datetime
    author: UserResponse
    
