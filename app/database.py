from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
# postgresql://username:password@host:port/database

# sqlAlchemy_database_url="postgresql://postgres:1234@localhost/postgres"
sqlAlchemy_database_url = "postgresql://postgres:1234@localhost:5432/postgres"

engine=create_engine(sqlAlchemy_database_url)

SessionLocal=sessionmaker(autoflush=False,bind=engine)
Base= declarative_base()

def get_db():
  db=SessionLocal()
  try:
    yield db
  finally :
    db.close()
