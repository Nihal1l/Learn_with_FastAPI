from sqlalchemy.orm import Session
from app import models, schemas, crud
from app.database import SessionLocal
from datetime import datetime, timedelta
from jose import jwt
import hashlib
from passlib.context import CryptContext
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from passlib.context import CryptContext




JWT_SECRET_KEY = "nihal"
ALGORITHM = "HS256"
# Create a password context with bcrypt
pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")
def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def get_users(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.User).offset(skip).limit(limit).all()

# Define the password hashing context
# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def create_user(db: Session, user: schemas.UserCreate):
    hash_pass=get_password_hash(user.password)
    db_user = models.User(email=user.email, hashed_password=hash_pass, username=user.username, is_active=user.is_active, role=user.role)
    token=crud.create_access_token(db_user)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return {"db_user": db_user, "token": token}



def create_access_token(user):
    print("Creating access token for user:", user.email)
    try:
        claims = {
            "id": user.id,
            "email": user.email,
            "username": user.username,
            "is_active": user.is_active,
            "password": user.hashed_password,
            "role": user.role,
            "exp": datetime.utcnow() + timedelta(minutes=30),}
        return jwt.encode(claims=claims, key=JWT_SECRET_KEY, algorithm=ALGORITHM)
    except Exception as e:
        print(str(e))
        raise e




def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)  # no 72-byte limit

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def verify_token(token: str):
    try:
        payload = jwt.decode(token, key=JWT_SECRET_KEY)
        return payload
    except:
        raise HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Invalid authentication credentials",
    headers={"WWW-Authenticate": "Bearer"}
)
    
def check_active(token: str = Depends(oauth2_scheme)):
    print("Token in check_active:", token)
    payload = verify_token(token)
    print("Payload in check_active:", payload)
    active= payload.get("is_active")
    if not active:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Inactive user", headers={"WWW-Authenticate": "Bearer"})
    else:
        return payload
    
def check_admin(payload: str = Depends(check_active)):
    print("Payload in check_admin:", payload)
    # payload = verify_token(token)
    role= payload.get("role")
    print("Role in check_admin:", role)
    if role!="admin":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are not admin")
    else:
        return payload
