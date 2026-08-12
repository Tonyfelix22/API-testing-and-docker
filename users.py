import uuid
import bcrypt
from database import get_session
from models import Users


def create_user(first_name, email, password, last_name=None, county=None):
    session = get_session()

    existing = session.query(Users).filter(Users.email == email).first()
    if existing:
        session.close()
        raise ValueError(f"A user with email '{email}' already exists.")

    hashed_pw = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    new_user = Users(
        id=str(uuid.uuid4()),
        first_name=first_name,
        last_name=last_name,
        email=email,
        password=hashed_pw,
        county=county,
    )
    session.add(new_user)
    session.commit()
    session.refresh(new_user)
    session.close()
    return new_user


def get_user_by_id(user_id):
    session = get_session()
    user = session.query(Users).filter(Users.id == user_id).first()
    session.close()
    return user


def get_user_by_email(email):
    session = get_session()
    user = session.query(Users).filter(Users.email == email).first()
    session.close()
    return user


def get_all_users():
    session = get_session()
    users = session.query(Users).all()
    session.close()
    return users


def authenticate_user(email, password):
    session = get_session()
    user = session.query(Users).filter(Users.email == email).first()
    session.close()
    if user and bcrypt.checkpw(password.encode('utf-8'), user.password.encode('utf-8')):
        return user
    return None


def update_user(user_id, **fields):
    session = get_session()
    user = session.query(Users).filter(Users.id == user_id).first()
    if not user:
        session.close()
        raise ValueError(f"No user found with id {user_id}")

    for key, value in fields.items():
        setattr(user, key, value)

    session.commit()
    session.refresh(user)
    session.close()
    return user


def delete_user(user_id):
    session = get_session()
    user = session.query(Users).filter(Users.id == user_id).first()
    if not user:
        session.close()
        raise ValueError(f"No user found with id {user_id}")

    session.delete(user)
    session.commit()
    session.close()
    return {"message": f"User {user_id} deleted"}