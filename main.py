from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import session
from sqlalchemy import select
import models
from my_models import Product
from database import SessionLocal,engine
import database_models

app=FastAPI(title="Max Native Postgres Backend")
app.add_middleware(
  CORSMiddleware

)
myProducts=[
  Product(id=1,name="Dinesh",description="happy to see this product", price=434, quantity=23)
]
database_models.Base.metadata.create_all(bind=engine)

def get_db():
  db=SessionLocal()
  try:
    yield db
  finally :
    db.close()



def init_db():
  db=SessionLocal()
  count=db.query(database_models.Product).count
  if count==0:
    for product in myProducts:
      db.add(database_models.Product(**product.model_dump()))
    db.commit()
    print("data is inserted")
  else :
    print("count is not zero")
init_db()


@app.get("/")
def greet():
  return "Hello Dinesh Bhati"

@app.get('/getAllProdcuts')
def get_all_products(db:session=Depends(get_db)):
  db_products=db.query(database_models.Product).all()
  return db_products

@app.get('/product/{id}')
def get_product_by_id(id:int, db:session=Depends(get_db)):
  db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()

  if db_product:
    return db_product
  return "Product not Fount"

@app.post('/add/product')
def add_product( myProduct:Product,db:session=Depends(get_db)):
   db.add(database_models.Product(**myProduct.model_dump()))
   db.commit()
   return myProduct

@app.put('/product')
def update_product( myProduct:Product,id:int,db:session=Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
      db_product.name=myProduct.name
      db_product.description=myProduct.description
      db_product.price=myProduct.price
      db_product.quantity=myProduct.quantity
      db.commit()
      return "Product updated"

    else:
      return "Product Not Found"

@app.delete('/product')
def delete_product(id:int,db:session=Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
      db.delete(db_product)
      db.commit()
      return "Product deleted"

    else:
      return "Product Not Found"





# @app.on_event("startup")
# async def startup_event():
#     async with async_engine.begin() as conn:
#         # FIX: Changed create_create_all to create_all
#         await conn.run_sync(Base.metadata.create_all)



# @app.post("/api/v1/users", status_code=201)
# async def register_user(payload: UserCreateSchema, db: AsyncSession = Depends(get_db_session)):
#     query = select(models.UserModel).where(models.UserModel.email == payload.email)
#     result = await db.execute(query)
#     existing_user = result.scalar_one_or_none()

#     if existing_user:
#         raise HTTPException(status_code=400, detail="This email is already registered")

#     new_user = models.UserModel(
#         full_name=payload.full_name,
#         email=payload.email
#     )
#     db.add(new_user)
#     await db.flush()  # Populates new_user.id
#     await db.commit() # FIX: Commits the transaction permanently to localdb!

#     return {
#         "success": True,
#         "user_id": new_user.id,
#         "message": f"Successfully created user account for {new_user.full_name}"
#     }

