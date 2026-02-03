from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    email = Column(String)
    password_hash = Column(String)
    created_at = Column(Time, nullable=True, server_default=text("now()"))


class DailyNotes(Base):
    __tablename__ = "daily_notes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    note_date = Column(Date, nullable=True)
    title = Column(String, nullable=True)
    content = Column(String)
    is_pinned = Column(Boolean, nullable=True)
    created_at = Column(Time, nullable=True, server_default=text("now()"))


class VegetablePrices(Base):
    __tablename__ = "vegetable_prices"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    price_date = Column(Date, nullable=True)
    vegetable_name = Column(String)
    price_per_kg = Column(String)


class MonthlyExpenses(Base):
    __tablename__ = "monthly_expenses"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    expense_date = Column(Date, nullable=True)
    category = Column(String, nullable=True)
    amount = Column(String)
    note = Column(String, nullable=True)
    created_at = Column(Time, nullable=True, server_default=text("now()"))


class GroceryNotes(Base):
    __tablename__ = "grocery_notes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    title = Column(String, nullable=True)
    created_at = Column(Time, nullable=True, server_default=text("now()"))


class GroceryItems(Base):
    __tablename__ = "grocery_items"

    id = Column(Integer, primary_key=True, autoincrement=True)
    grocery_note_id = Column(Integer)
    item_name = Column(String)
    quantity = Column(String, nullable=True)
    is_checked = Column(Boolean, nullable=True)


