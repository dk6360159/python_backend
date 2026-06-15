
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
db_url="postgresql://dinesh@localhost:5432/dinesh"
engine= create_engine(db_url)
SessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)


# from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
# from sqlalchemy.orm import DeclarativeBase

# DATABASE_URL="postgresql+asyncpg://dinesh@localhost:5432/postgres"

# async_engine= create_async_engine(DATABASE_URL,echo=True)
# AsyncSessionFactory= async_sessionmaker(
#   bind=async_engine,
#   class_=AsyncSession,
#   expire_on_commit=False
# )

# class Base(DeclarativeBase):
#   pass

# async def get_db_session():
#   async with AsyncSessionFactory() as session:
#     try:
#       yield session
#       await session.commit()

#     except Exception:
#       await session.rollback()
#       raise

