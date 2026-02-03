from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    name: str
    email: str
    password_hash: str
    created_at: Optional[datetime.time]=None


class ReadUsers(BaseModel):
    name: str
    email: str
    password_hash: str
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class DailyNotes(BaseModel):
    user_id: int
    note_date: Optional[datetime.date]=None
    title: Optional[str]=None
    content: str
    is_pinned: Optional[bool]=None
    created_at: Optional[datetime.time]=None


class ReadDailyNotes(BaseModel):
    user_id: int
    note_date: Optional[datetime.date]=None
    title: Optional[str]=None
    content: str
    is_pinned: Optional[bool]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class VegetablePrices(BaseModel):
    user_id: int
    price_date: Optional[datetime.date]=None
    vegetable_name: str
    price_per_kg: Any


class ReadVegetablePrices(BaseModel):
    user_id: int
    price_date: Optional[datetime.date]=None
    vegetable_name: str
    price_per_kg: Any
    class Config:
        from_attributes = True


class MonthlyExpenses(BaseModel):
    user_id: int
    expense_date: Optional[datetime.date]=None
    category: Optional[str]=None
    amount: Any
    note: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadMonthlyExpenses(BaseModel):
    user_id: int
    expense_date: Optional[datetime.date]=None
    category: Optional[str]=None
    amount: Any
    note: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class GroceryNotes(BaseModel):
    user_id: int
    title: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadGroceryNotes(BaseModel):
    user_id: int
    title: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class GroceryItems(BaseModel):
    grocery_note_id: int
    item_name: str
    quantity: Optional[str]=None
    is_checked: Optional[bool]=None


class ReadGroceryItems(BaseModel):
    grocery_note_id: int
    item_name: str
    quantity: Optional[str]=None
    is_checked: Optional[bool]=None
    class Config:
        from_attributes = True




class PostVegetablePrices(BaseModel):
    user_id: Any = Field(...)
    price_date: Optional[Any]=None
    vegetable_name: str = Field(..., max_length=100)
    price_per_kg: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutVegetablePricesId(BaseModel):
    id: Any = Field(...)
    user_id: Any = Field(...)
    price_date: Optional[Any]=None
    vegetable_name: str = Field(..., max_length=100)
    price_per_kg: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostMonthlyExpenses(BaseModel):
    user_id: Any = Field(...)
    expense_date: Optional[Any]=None
    category: Optional[str]=None
    amount: str = Field(..., max_length=100)
    note: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutMonthlyExpensesId(BaseModel):
    id: Any = Field(...)
    user_id: Any = Field(...)
    expense_date: Optional[Any]=None
    category: Optional[str]=None
    amount: str = Field(..., max_length=100)
    note: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostGroceryNotes(BaseModel):
    user_id: Any = Field(...)
    title: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostGroceryItems(BaseModel):
    grocery_note_id: Any = Field(...)
    item_name: str = Field(..., max_length=150)
    quantity: Optional[str]=None
    is_checked: Optional[bool]=None

    class Config:
        from_attributes = True



class PutGroceryItemsId(BaseModel):
    id: Any = Field(...)
    grocery_note_id: Any = Field(...)
    item_name: str = Field(..., max_length=150)
    quantity: Optional[str]=None
    is_checked: Optional[bool]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Any = Field(...)
    name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=150)
    password_hash: str = Field(..., max_length=100)
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostDailyNotes(BaseModel):
    user_id: Any = Field(...)
    note_date: Optional[Any]=None
    title: Optional[str]=None
    content: str = Field(..., max_length=100)
    is_pinned: Optional[bool]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=150)
    password_hash: str = Field(..., max_length=100)
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutDailyNotesId(BaseModel):
    id: Any = Field(...)
    user_id: Any = Field(...)
    note_date: Optional[Any]=None
    title: Optional[str]=None
    content: str = Field(..., max_length=100)
    is_pinned: Optional[bool]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutGroceryNotesId(BaseModel):
    id: Any = Field(...)
    user_id: Any = Field(...)
    title: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDailyNotesIdQueryParams(BaseModel):
    """Query parameter validation for delete_daily_notes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMonthlyExpensesIdQueryParams(BaseModel):
    """Query parameter validation for delete_monthly_expenses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDailyNotesIdQueryParams(BaseModel):
    """Query parameter validation for get_daily_notes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGroceryNotesIdQueryParams(BaseModel):
    """Query parameter validation for delete_grocery_notes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetVegetablePricesIdQueryParams(BaseModel):
    """Query parameter validation for get_vegetable_prices_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGroceryNotesIdQueryParams(BaseModel):
    """Query parameter validation for get_grocery_notes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGroceryItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_grocery_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMonthlyExpensesIdQueryParams(BaseModel):
    """Query parameter validation for get_monthly_expenses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGroceryItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_grocery_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVegetablePricesIdQueryParams(BaseModel):
    """Query parameter validation for delete_vegetable_prices_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
