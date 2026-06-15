from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

sqlAlchemy_database_url="postgresql://postgres:postgres@localhost/dinesh"


engine=create_engine(sqlAlchemy_database_url)

SessionLocal=sessionmaker(autoflush=False,bind=engine)
Base= declarative_base()

def get_db():
  db=SessionLocal()
  try:
    yield db
  finally :
    db.close()
