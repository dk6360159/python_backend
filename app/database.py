from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from app.config import settings
# postgresql://username:password@host:port/database

# sqlAlchemy_database_url="postgresql://postgres:1234@localhost/postgres"
sqlAlchemy_database_url = f"postgresql://{settings.database_username}:{settings.database_password}@{settings.database_hostname}:{settings.database_port}/{settings.database_name}"

print(f"data url is {sqlAlchemy_database_url}")
engine=create_engine(sqlAlchemy_database_url)

SessionLocal=sessionmaker(autoflush=False,bind=engine)
Base= declarative_base()

def get_db():
  db=SessionLocal()
  try:
    yield db
  finally :
    db.close()



# try:
#   conn=psycopg2.connect(
#     host="localhost",
#     database='postgres',user='postgres',password='1234',
#     cursor_factory=RealDictCursor
#     )
#   cursor=conn.cursor()
#   print("Database connection was succesful")
# except Exception as error:
#   print("Connection to Database Failed")
#   print("Error: ,",error)
#   time.sleep()

# finally:
#   print("finally printing")