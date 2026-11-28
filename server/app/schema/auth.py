from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, ConfigDict, EmailStr, Field

class UserRegister(BaseModel):
    username : str = Field(min_length=5, max_length=50)
    email : EmailStr = Field(min_length=5, max_length=50)
    password : str = Field(min_length=8, max_length=128)
    confirm_password : str = Field(min_length=8, max_length=128)

class UserLogin(BaseModel):
    username : str = Field(min_length=5, max_length=50)
    password : str = Field(min_length=8, max_length=128)

class UserResponse(BaseModel):
    id : UUID
    username : str
    email : EmailStr
    is_active : bool
    created_at : datetime

    model_config = ConfigDict(from_attributes=True)

class TokenResponse(BaseModel):
    access_token : str
    token_type: str = 'bearer'

