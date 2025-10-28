from fastapi import FastAPI, Query, Form, File, UploadFile, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud, models, schemas, database
from typing import Optional, Union
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
models.Base.metadata.create_all(bind=database.engine)
from pydantic import BaseModel

app = FastAPI()

class Car(BaseModel):  # ✅ PascalCase for class names
    one: str
    two: int

@app.post("/post_test/")
def unit_test2(item: Car):  # ✅ lowercase for parameter names
    return {"one": item.one, "two": item.two}

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/test/")
def unit_test1():
    return {"message": "Test1 endpoint is working!"}




def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/users/")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_username(db, username=user.username)
    if db_user:
        raise HTTPException(status_code=400, detail="Username  already registered")
    return crud.create_user(db=db, user=user)

@app.get("/users/{user_id}", response_model=schemas.User)
def read_user(user_id: int, db: Session = Depends(get_db)):
    db_user = crud.get_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user


@app.post("/login/")
def login_user(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    db_user = crud.get_user_by_username(db, username=form_data.username)
    if not db_user:
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    if crud.verify_password(form_data.password, db_user.hashed_password):
        token = crud.create_access_token(db_user)
        return {"access_token": token, "token_type": "bearer"}
    raise HTTPException(status_code=401, detail="Incorrect username or password")


@app.get("/users/", response_model=list[schemas.User], dependencies=[Depends(crud.check_admin)])
def read_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    print("inside read users")
    users = crud.get_users(db, skip=skip, limit=limit)
    print("last users")
    return users

@app.post("/items/", response_model=schemas.Item)
def create_item_for_user(
    user_id: int, item: schemas.ItemCreate, db: Session = Depends(get_db)
):
    return crud.create_user_item(db=db, item=item, user_id=user_id)

@app.get("/items/", response_model=list[schemas.Item])
def read_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    items = crud.get_items(db, skip=skip, limit=limit)
    return items


