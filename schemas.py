from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    currency_code: Optional[str]=None
    initial_balance: Optional[float]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    currency_code: Optional[str]=None
    initial_balance: Optional[float]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    type: Optional[str]=None
    icon_name: Optional[str]=None
    color_hex: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[Any]=None


class ReadCategories(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    type: Optional[str]=None
    icon_name: Optional[str]=None
    color_hex: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    user_id: Optional[int]=None
    category_id: Optional[int]=None
    type: Optional[str]=None
    amount: Optional[float]=None
    description: Optional[str]=None
    transaction_date: Optional[datetime.date]=None
    notes: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadTransactions(BaseModel):
    user_id: Optional[int]=None
    category_id: Optional[int]=None
    type: Optional[str]=None
    amount: Optional[float]=None
    description: Optional[str]=None
    transaction_date: Optional[datetime.date]=None
    notes: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PutCategoriesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    name: Optional[str]=None
    type: Optional[str]=None
    icon_name: Optional[str]=None
    color_hex: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    currency_code: Optional[str]=None
    initial_balance: Optional[Any]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTransactions(BaseModel):
    user_id: Optional[int]=None
    category_id: Optional[int]=None
    type: Optional[str]=None
    amount: Optional[Any]=None
    description: Optional[str]=None
    transaction_date: Optional[Any]=None
    notes: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTransactionsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    category_id: Optional[int]=None
    type: Optional[str]=None
    amount: Optional[Any]=None
    description: Optional[str]=None
    transaction_date: Optional[Any]=None
    notes: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    type: Optional[str]=None
    icon_name: Optional[str]=None
    color_hex: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    currency_code: Optional[str]=None
    initial_balance: Optional[Any]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
