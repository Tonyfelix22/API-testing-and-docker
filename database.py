#create a database engine and open the connection string
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os

#this is the connection string of the database
#db_url =os.environ.get("postgresql://postgres:@localhost:5432/library")
db_url = os.environ["DATABASE_URL"]
engine = create_engine(db_url)
SessionLocal = sessionmaker(bind=engine , autoflush=False, autocommit=False)

def get_session():
   return SessionLocal()