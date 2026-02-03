from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                pass

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            pass

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                pass

        raise HTTPException(
            status_code=422,
            detail=f"Improper format in datetime: {date_string}. Expected YYYY-MM-DD or DD-MM-YYYY",
        )


async def get_vegetable_prices(request: Request, db: Session):

    query = db.query(models.VegetablePrices)

    vegetable_prices_all = query.all()
    vegetable_prices_all = (
        [new_data.to_dict() for new_data in vegetable_prices_all]
        if vegetable_prices_all
        else vegetable_prices_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vegetable_prices_all": vegetable_prices_all},
    }
    return res


async def post_vegetable_prices(
    request: Request,
    db: Session,
    raw_data: schemas.PostVegetablePrices,
):
    user_id: Union[int, float] = raw_data.user_id
    price_date: datetime.date = convert_to_datetime(raw_data.price_date)
    vegetable_name: str = raw_data.vegetable_name
    price_per_kg: str = raw_data.price_per_kg

    record_to_be_added = {
        "user_id": "user_id",
        "price_date": "price_date",
        "price_per_kg": "price_per_kg",
        "vegetable_name": "vegetable_name",
    }
    new_vegetable_prices = models.VegetablePrices(**record_to_be_added)
    db.add(new_vegetable_prices)
    db.commit()
    db.refresh(new_vegetable_prices)
    vegetable_prices_inserted_record = new_vegetable_prices.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vegetable_prices_inserted_record": vegetable_prices_inserted_record},
    }
    return res


async def put_vegetable_prices_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutVegetablePricesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    price_date: datetime.date = convert_to_datetime(raw_data.price_date)
    vegetable_name: str = raw_data.vegetable_name
    price_per_kg: str = raw_data.price_per_kg

    query = db.query(models.VegetablePrices)
    query = query.filter(and_(models.VegetablePrices.id == id))
    vegetable_prices_edited_record = query.first()

    if vegetable_prices_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "price_date": price_date,
            "price_per_kg": price_per_kg,
            "vegetable_name": vegetable_name,
        }.items():
            setattr(vegetable_prices_edited_record, key, value)

        db.commit()

        db.refresh(vegetable_prices_edited_record)

        vegetable_prices_edited_record = (
            vegetable_prices_edited_record.to_dict()
            if hasattr(vegetable_prices_edited_record, "to_dict")
            else vars(vegetable_prices_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vegetable_prices_edited_record": vegetable_prices_edited_record},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def delete_daily_notes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.DailyNotes)
    query = query.filter(and_(models.DailyNotes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        daily_notes_deleted = record_to_delete.to_dict()
    else:
        daily_notes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_notes_deleted": daily_notes_deleted},
    }
    return res


async def post_monthly_expenses(
    request: Request,
    db: Session,
    raw_data: schemas.PostMonthlyExpenses,
):
    user_id: Union[int, float] = raw_data.user_id
    expense_date: datetime.date = convert_to_datetime(raw_data.expense_date)
    category: str = raw_data.category
    amount: str = raw_data.amount
    note: str = raw_data.note
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "note": "note",
        "amount": "amount",
        "user_id": "user_id",
        "category": "category",
        "created_at": "created_at",
        "expense_date": "expense_date",
    }
    new_monthly_expenses = models.MonthlyExpenses(**record_to_be_added)
    db.add(new_monthly_expenses)
    db.commit()
    db.refresh(new_monthly_expenses)
    monthly_expenses_inserted_record = new_monthly_expenses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"monthly_expenses_inserted_record": monthly_expenses_inserted_record},
    }
    return res


async def put_monthly_expenses_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMonthlyExpensesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    expense_date: datetime.date = convert_to_datetime(raw_data.expense_date)
    category: str = raw_data.category
    amount: str = raw_data.amount
    note: str = raw_data.note
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.MonthlyExpenses)
    query = query.filter(and_(models.MonthlyExpenses.id == id))
    monthly_expenses_edited_record = query.first()

    if monthly_expenses_edited_record:
        for key, value in {
            "id": id,
            "note": note,
            "amount": amount,
            "user_id": user_id,
            "category": category,
            "created_at": created_at,
            "expense_date": expense_date,
        }.items():
            setattr(monthly_expenses_edited_record, key, value)

        db.commit()

        db.refresh(monthly_expenses_edited_record)

        monthly_expenses_edited_record = (
            monthly_expenses_edited_record.to_dict()
            if hasattr(monthly_expenses_edited_record, "to_dict")
            else vars(monthly_expenses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"monthly_expenses_edited_record": monthly_expenses_edited_record},
    }
    return res


async def delete_monthly_expenses_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MonthlyExpenses)
    query = query.filter(and_(models.MonthlyExpenses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        monthly_expenses_deleted = record_to_delete.to_dict()
    else:
        monthly_expenses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"monthly_expenses_deleted": monthly_expenses_deleted},
    }
    return res


async def post_grocery_notes(
    request: Request,
    db: Session,
    raw_data: schemas.PostGroceryNotes,
):
    user_id: Union[int, float] = raw_data.user_id
    title: str = raw_data.title
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "title": "title",
        "user_id": "user_id",
        "created_at": "created_at",
    }
    new_grocery_notes = models.GroceryNotes(**record_to_be_added)
    db.add(new_grocery_notes)
    db.commit()
    db.refresh(new_grocery_notes)
    grocery_notes_inserted_record = new_grocery_notes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grocery_notes_inserted_record": grocery_notes_inserted_record},
    }
    return res


async def get_daily_notes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.DailyNotes)
    query = query.filter(and_(models.DailyNotes.id == id))

    daily_notes_one = query.first()

    daily_notes_one = (
        (
            daily_notes_one.to_dict()
            if hasattr(daily_notes_one, "to_dict")
            else vars(daily_notes_one)
        )
        if daily_notes_one
        else daily_notes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_notes_one": daily_notes_one},
    }
    return res


async def delete_grocery_notes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.GroceryNotes)
    query = query.filter(and_(models.GroceryNotes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        grocery_notes_deleted = record_to_delete.to_dict()
    else:
        grocery_notes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grocery_notes_deleted": grocery_notes_deleted},
    }
    return res


async def post_grocery_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostGroceryItems,
):
    grocery_note_id: Union[int, float] = raw_data.grocery_note_id
    item_name: str = raw_data.item_name
    quantity: str = raw_data.quantity
    is_checked: bool = raw_data.is_checked

    record_to_be_added = {
        "quantity": "quantity",
        "item_name": "item_name",
        "is_checked": "is_checked",
        "grocery_note_id": "grocery_note_id",
    }
    new_grocery_items = models.GroceryItems(**record_to_be_added)
    db.add(new_grocery_items)
    db.commit()
    db.refresh(new_grocery_items)
    grocery_items_inserted_record = new_grocery_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grocery_items_inserted_record": grocery_items_inserted_record},
    }
    return res


async def put_grocery_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutGroceryItemsId,
):
    id: Union[int, float] = raw_data.id
    grocery_note_id: Union[int, float] = raw_data.grocery_note_id
    item_name: str = raw_data.item_name
    quantity: str = raw_data.quantity
    is_checked: bool = raw_data.is_checked

    query = db.query(models.GroceryItems)
    query = query.filter(and_(models.GroceryItems.id == id))
    grocery_items_edited_record = query.first()

    if grocery_items_edited_record:
        for key, value in {
            "id": id,
            "quantity": quantity,
            "item_name": item_name,
            "is_checked": is_checked,
            "grocery_note_id": grocery_note_id,
        }.items():
            setattr(grocery_items_edited_record, key, value)

        db.commit()

        db.refresh(grocery_items_edited_record)

        grocery_items_edited_record = (
            grocery_items_edited_record.to_dict()
            if hasattr(grocery_items_edited_record, "to_dict")
            else vars(grocery_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grocery_items_edited_record": grocery_items_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_daily_notes(request: Request, db: Session):

    query = db.query(models.DailyNotes)

    daily_notes_all = query.all()
    daily_notes_all = (
        [new_data.to_dict() for new_data in daily_notes_all]
        if daily_notes_all
        else daily_notes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_notes_all": daily_notes_all},
    }
    return res


async def get_vegetable_prices_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.VegetablePrices)
    query = query.filter(and_(models.VegetablePrices.id == id))

    vegetable_prices_one = query.first()

    vegetable_prices_one = (
        (
            vegetable_prices_one.to_dict()
            if hasattr(vegetable_prices_one, "to_dict")
            else vars(vegetable_prices_one)
        )
        if vegetable_prices_one
        else vegetable_prices_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vegetable_prices_one": vegetable_prices_one},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "email": email,
            "created_at": created_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_grocery_notes(request: Request, db: Session):

    query = db.query(models.GroceryNotes)

    grocery_notes_all = query.all()
    grocery_notes_all = (
        [new_data.to_dict() for new_data in grocery_notes_all]
        if grocery_notes_all
        else grocery_notes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grocery_notes_all": grocery_notes_all},
    }
    return res


async def get_grocery_notes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.GroceryNotes)
    query = query.filter(and_(models.GroceryNotes.id == id))

    grocery_notes_one = query.first()

    grocery_notes_one = (
        (
            grocery_notes_one.to_dict()
            if hasattr(grocery_notes_one, "to_dict")
            else vars(grocery_notes_one)
        )
        if grocery_notes_one
        else grocery_notes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grocery_notes_one": grocery_notes_one},
    }
    return res


async def get_grocery_items(request: Request, db: Session):

    query = db.query(models.GroceryItems)

    grocery_items_all = query.all()
    grocery_items_all = (
        [new_data.to_dict() for new_data in grocery_items_all]
        if grocery_items_all
        else grocery_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grocery_items_all": grocery_items_all},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_grocery_items_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.GroceryItems)
    query = query.filter(and_(models.GroceryItems.id == id))

    grocery_items_one = query.first()

    grocery_items_one = (
        (
            grocery_items_one.to_dict()
            if hasattr(grocery_items_one, "to_dict")
            else vars(grocery_items_one)
        )
        if grocery_items_one
        else grocery_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grocery_items_one": grocery_items_one},
    }
    return res


async def get_monthly_expenses(request: Request, db: Session):

    query = db.query(models.MonthlyExpenses)

    monthly_expenses_all = query.all()
    monthly_expenses_all = (
        [new_data.to_dict() for new_data in monthly_expenses_all]
        if monthly_expenses_all
        else monthly_expenses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"monthly_expenses_all": monthly_expenses_all},
    }
    return res


async def get_monthly_expenses_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.MonthlyExpenses)
    query = query.filter(and_(models.MonthlyExpenses.id == id))

    monthly_expenses_one = query.first()

    monthly_expenses_one = (
        (
            monthly_expenses_one.to_dict()
            if hasattr(monthly_expenses_one, "to_dict")
            else vars(monthly_expenses_one)
        )
        if monthly_expenses_one
        else monthly_expenses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"monthly_expenses_one": monthly_expenses_one},
    }
    return res


async def post_daily_notes(
    request: Request,
    db: Session,
    raw_data: schemas.PostDailyNotes,
):
    user_id: Union[int, float] = raw_data.user_id
    note_date: datetime.date = convert_to_datetime(raw_data.note_date)
    title: str = raw_data.title
    content: str = raw_data.content
    is_pinned: bool = raw_data.is_pinned
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "title": "title",
        "content": "content",
        "user_id": "user_id",
        "is_pinned": "is_pinned",
        "note_date": "note_date",
        "created_at": "created_at",
    }
    new_daily_notes = models.DailyNotes(**record_to_be_added)
    db.add(new_daily_notes)
    db.commit()
    db.refresh(new_daily_notes)
    daily_notes_inserted_record = new_daily_notes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_notes_inserted_record": daily_notes_inserted_record},
    }
    return res


async def delete_grocery_items_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.GroceryItems)
    query = query.filter(and_(models.GroceryItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        grocery_items_deleted = record_to_delete.to_dict()
    else:
        grocery_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grocery_items_deleted": grocery_items_deleted},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    name: str = raw_data.name
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "name": "name",
        "email": "email",
        "created_at": "created_at",
        "password_hash": "password_hash",
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_daily_notes_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDailyNotesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    note_date: datetime.date = convert_to_datetime(raw_data.note_date)
    title: str = raw_data.title
    content: str = raw_data.content
    is_pinned: bool = raw_data.is_pinned
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.DailyNotes)
    query = query.filter(and_(models.DailyNotes.id == id))
    daily_notes_edited_record = query.first()

    if daily_notes_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "content": content,
            "user_id": user_id,
            "is_pinned": is_pinned,
            "note_date": note_date,
            "created_at": created_at,
        }.items():
            setattr(daily_notes_edited_record, key, value)

        db.commit()

        db.refresh(daily_notes_edited_record)

        daily_notes_edited_record = (
            daily_notes_edited_record.to_dict()
            if hasattr(daily_notes_edited_record, "to_dict")
            else vars(daily_notes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_notes_edited_record": daily_notes_edited_record},
    }
    return res


async def put_grocery_notes_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutGroceryNotesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    title: str = raw_data.title
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.GroceryNotes)
    query = query.filter(and_(models.GroceryNotes.id == id))
    grocery_notes_edited_record = query.first()

    if grocery_notes_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "user_id": user_id,
            "created_at": created_at,
        }.items():
            setattr(grocery_notes_edited_record, key, value)

        db.commit()

        db.refresh(grocery_notes_edited_record)

        grocery_notes_edited_record = (
            grocery_notes_edited_record.to_dict()
            if hasattr(grocery_notes_edited_record, "to_dict")
            else vars(grocery_notes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grocery_notes_edited_record": grocery_notes_edited_record},
    }
    return res


async def delete_vegetable_prices_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.VegetablePrices)
    query = query.filter(and_(models.VegetablePrices.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vegetable_prices_deleted = record_to_delete.to_dict()
    else:
        vegetable_prices_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vegetable_prices_deleted": vegetable_prices_deleted},
    }
    return res
