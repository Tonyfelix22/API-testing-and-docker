from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel
from typing import Optional

from database import engine
from models import  Base
import books as books_service
import users as users_service
from slowapi import Limiter,_rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded


Base.metadata.create_all(bind=engine)

app = FastAPI()
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
# ---- Pydantic schemas (define what the API expects/returns) ----

class BookCreate(BaseModel):
    title: str
    author: str
    description: Optional[str] = None
    publish_year: str

class UserCreate(BaseModel):
    first_name: str
    last_name: Optional[str] = None
    email: str
    password: str
    county: Optional[str] = None

class LoginRequest(BaseModel):
    email: str
    password: str


# ---- Book endpoints ----

@app.post("/books")
def api_create_book(book: BookCreate):
    return books_service.create_book(
        title=book.title,
        author=book.author,
        description=book.description,
        publish_year=book.publish_year,
    )

@app.get("/books")
@limiter.limit("20 per minute")
def api_get_all_books(request:Request,search: Optional[str] = None,limit:int=10,offset:int=0):
    if search:
        return books_service.search_books(search)
    return books_service.get_all_books(limit=limit, offset=offset)

@app.get("/books/{book_id}")
@limiter.limit("5/minute")
def api_get_book(book_id: str):
    book = books_service.get_book_by_id(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@app.patch("/books/{book_id}")
def api_update_book(book_id: str, fields: dict):
    return books_service.update_book(book_id, **fields)

@app.delete("/books/{book_id}")
def api_delete_book(book_id: str):
    return books_service.delete_book(book_id)


# ---- User endpoints ----

@app.post("/users")
def api_create_user(user: UserCreate):
    return users_service.create_user(
        first_name=user.first_name,
        last_name=user.last_name,
        email=user.email,
        password=user.password,
        county=user.county,
    )

@app.get("/users")
def api_get_all_users():
    return users_service.get_all_users()

@app.get("/users/{user_id}")
def api_get_user(user_id: str):
    user = users_service.get_user_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.post("/login")
def api_login(credentials: LoginRequest):
    user = users_service.authenticate_user(credentials.email, credentials.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    return {"message": "Login successful", "user_id": user.id}

@app.delete("/users/{user_id}")
def api_delete_user(user_id: str):
    return users_service.delete_user(user_id)