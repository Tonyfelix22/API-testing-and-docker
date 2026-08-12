
import uuid
from database import get_session
from models import Books


def create_book(title, author, description, publish_year):
    session = get_session()
    new_book = Books(
        id=str(uuid.uuid4()),
        book_title=title,
        book_author=author,
        book_description=description,
        publish_year=publish_year,
    )
    session.add(new_book)
    session.commit()
    session.refresh(new_book)
    session.close()
    return new_book


def get_book_by_id(book_id):
    session = get_session()
    book = session.query(Books).filter(Books.id == book_id).first()
    session.close()
    return book


def get_all_books(limit: int = 100, offset: int = 0):
    session = get_session()
    books = session.query(Books).all()
    session.close()
    return books


def search_books(keyword):
    session = get_session()
    results = session.query(Books).filter(
        Books.book_title.ilike(f"%{keyword}%") |
        Books.book_author.ilike(f"%{keyword}%")
    ).all()
    session.close()
    return results


def update_book(book_id, **fields):
    session = get_session()
    book = session.query(Books).filter(Books.id == book_id).first()
    if not book:
        session.close()
        raise ValueError(f"No book found with id {book_id}")

    for key, value in fields.items():
        setattr(book, key, value)

    session.commit()
    session.refresh(book)
    session.close()
    return book


def delete_book(book_id):
    session = get_session()
    book = session.query(Books).filter(Books.id == book_id).first()
    if not book:
        session.close()
        raise ValueError(f"No book found with id {book_id}")

    session.delete(book)
    session.commit()
    session.close()
    return {"message": f"Book {book_id} deleted"}
