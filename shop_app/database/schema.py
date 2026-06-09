from pydantic import BaseModel
from typing import Optional
from .models import UserProfile
from datetime import date

class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: str
    age: Optional[int]
    phone_number: Optional[str]
    avatar: Optional[bool]
    status: Optional[str]
    password: Optional[str]
    date_register: date

class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: str
    age: Optional[int]
    phone_number: Optional[str]
    avatar: Optional[bool]
    password: Optional[str]

class CategoryInputSchema(BaseModel):
    category_image: str
    category_image: str


class CategoryOutSchema(BaseModel):
    id: int
    category_image: str
    category_image: str


class SubCategorySchema(BaseModel):
    id: int
    subcategory_name: str
    category_id: int

class UserLoginSchema(BaseModel):
    username: str
    password: str