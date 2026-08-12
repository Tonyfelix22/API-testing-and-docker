from typing import Optional
import datetime

from sqlalchemy import Date, ForeignKeyConstraint, PrimaryKeyConstraint, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

class Base(DeclarativeBase):
    pass


class Books(Base):
    __tablename__ = 'books'
    __table_args__ = (
        PrimaryKeyConstraint('id', name='books_pkey'),
    )

    id: Mapped[str] = mapped_column(String(60), primary_key=True)
    book_title: Mapped[str] = mapped_column(String(60), nullable=False)
    book_author: Mapped[str] = mapped_column(String(60), nullable=False)
    publish_year: Mapped[str] = mapped_column(String(60), nullable=False)
    book_description: Mapped[Optional[str]] = mapped_column(String(600))

    borrowings: Mapped[list['Borrowings']] = relationship('Borrowings', back_populates='book')


class Users(Base):
    __tablename__ = 'users'
    __table_args__ = (
        PrimaryKeyConstraint('id', name='users_pkey'),
    )

    id: Mapped[str] = mapped_column(String(60), primary_key=True)
    first_name: Mapped[str] = mapped_column(String(60), nullable=False)
    email: Mapped[str] = mapped_column(String(60), nullable=False)
    password: Mapped[str] = mapped_column(String(200), nullable=False)
    last_name: Mapped[Optional[str]] = mapped_column(String(60))
    county: Mapped[Optional[str]] = mapped_column(String)
    created_at: Mapped[Optional[datetime.date]] = mapped_column(Date)

    borrowings: Mapped[list['Borrowings']] = relationship('Borrowings', back_populates='user')


class Borrowings(Base):
    __tablename__ = 'borrowings'
    __table_args__ = (
        ForeignKeyConstraint(['book_id'], ['books.id'], name='borrowings_book_id_fkey'),
        ForeignKeyConstraint(['user_id'], ['users.id'], name='borrowings_user_id_fkey'),
        PrimaryKeyConstraint('id', name='borrowings_pkey')
    )

    id: Mapped[str] = mapped_column(String(60), primary_key=True)
    user_id: Mapped[str] = mapped_column(String(60), nullable=False)
    borrow_date: Mapped[Optional[datetime.date]] = mapped_column(Date)
    return_date: Mapped[Optional[datetime.date]] = mapped_column(Date)
    book_id: Mapped[Optional[str]] = mapped_column(String(60))

    book: Mapped[Optional['Books']] = relationship('Books', back_populates='borrowings')
    user: Mapped['Users'] = relationship('Users', back_populates='borrowings')
