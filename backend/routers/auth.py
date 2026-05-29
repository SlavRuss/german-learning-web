from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from datetime import datetime, timedelta
from jose import JWTError, jwt
import hashlib
import os
import secrets

router = APIRouter(prefix="/api/auth", tags=["auth"])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-me")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7

def get_password_hash(password):
    salt = secrets.token_hex(16)
    hash_obj = hashlib.sha256((password + salt).encode())
    return f"{salt}:{hash_obj.hexdigest()}"

def verify_password(plain_password, hashed_password):
    try:
        salt, hash_value = hashed_password.split(":")
        hash_obj = hashlib.sha256((plain_password + salt).encode())
        return hash_obj.hexdigest() == hash_value
    except:
        return False

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def fix_user_data(user):
    user_dict = dict(user)
    if user_dict.get('current_level') is None or user_dict.get('current_level') == 'null':
        user_dict['current_level'] = 'A1'
    if user_dict.get('current_day') is None or user_dict.get('current_day') == 0:
        user_dict['current_day'] = 1
    if user_dict.get('completed_tasks') is None:
        user_dict['completed_tasks'] = 0
    if user_dict.get('daily_words_enabled') is None:
        user_dict['daily_words_enabled'] = 1
    if user_dict.get('notifications_enabled') is None:
        user_dict['notifications_enabled'] = 1
    if user_dict.get('translator_enabled') is None:
        user_dict['translator_enabled'] = 1
    if user_dict.get('blitz_enabled') is None:
        user_dict['blitz_enabled'] = 1
    if user_dict.get('adult_content') is None:
        user_dict['adult_content'] = 0
    if user_dict.get('reminder_time') is None:
        user_dict['reminder_time'] = '19:00'
    return user_dict

async def get_current_user(token: str = Depends(oauth2_scheme)):
    from backend.database import get_user_by_id, update_user
    
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("sub")
        if user_id is None:
            raise credentials_exception
        user_id = int(user_id)
    except JWTError:
        raise credentials_exception
    
    user = get_user_by_id(user_id)
    if user is None:
        raise credentials_exception
    
    fixed_user = fix_user_data(user)
    
    needs_update = False
    if fixed_user['current_level'] != user['current_level']:
        needs_update = True
    if fixed_user['current_day'] != user['current_day']:
        needs_update = True
    
    if needs_update:
        update_user(user_id, current_level=fixed_user['current_level'], current_day=fixed_user['current_day'])
    
    return fixed_user

def get_user_value(user, key, default=0):
    try:
        value = user.get(key)
        if value is None:
            return default
        return value
    except:
        return default

@router.post("/register")
async def register(user_data: dict):
    from backend.database import get_user_by_email, create_user, get_user_by_id
    
    username = user_data.get("username")
    email = user_data.get("email")
    password = user_data.get("password")
    
    if not username or len(username) < 2:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username must be at least 2 characters"
        )
    
    if not email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email is required"
        )
    
    if not password or len(password) < 6:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password must be at least 6 characters"
        )
    
    existing_user = get_user_by_email(email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    hashed_password = get_password_hash(password)
    
    user_id = create_user(username, email, hashed_password)
    user = get_user_by_id(user_id)
    fixed_user = fix_user_data(user)
    
    return {
        "id": fixed_user["id"],
        "username": fixed_user["username"],
        "email": fixed_user["email"],
        "current_level": fixed_user["current_level"],
        "current_day": fixed_user["current_day"],
        "completed_tasks": fixed_user["completed_tasks"],
        "daily_words_enabled": bool(fixed_user["daily_words_enabled"]),
        "notifications_enabled": bool(fixed_user["notifications_enabled"]),
        "translator_enabled": bool(fixed_user.get("translator_enabled", 1)),
        "blitz_enabled": bool(fixed_user.get("blitz_enabled", 1)),
        "reminder_time": fixed_user["reminder_time"],
        "adult_content": bool(fixed_user.get("adult_content", 0)),
        "created_at": fixed_user["created_at"]
    }

@router.post("/login")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    from backend.database import get_user_by_email
    
    user = get_user_by_email(form_data.username)
    
    if not user or not verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )
    
    access_token = create_access_token(data={"sub": str(user["id"])})
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/me")
async def get_me(current_user=Depends(get_current_user)):
    return {
        "id": current_user["id"],
        "username": current_user["username"],
        "email": current_user["email"],
        "current_level": current_user["current_level"],
        "current_day": current_user["current_day"],
        "completed_tasks": current_user["completed_tasks"],
        "daily_words_enabled": bool(current_user["daily_words_enabled"]),
        "notifications_enabled": bool(current_user["notifications_enabled"]),
        "translator_enabled": bool(current_user.get("translator_enabled", 1)),
        "blitz_enabled": bool(current_user.get("blitz_enabled", 1)),
        "reminder_time": current_user["reminder_time"],
        "adult_content": bool(current_user.get("adult_content", 0)),
        "created_at": current_user["created_at"]
    }

@router.put("/me")
async def update_me(
    update_data: dict,
    current_user=Depends(get_current_user)
):
    from backend.database import update_user, get_user_by_id
    
    allowed_fields = [
        'username', 'current_level', 'daily_words_enabled', 
        'notifications_enabled', 'reminder_time', 'adult_content', 
        'translator_enabled', 'blitz_enabled', 'current_day', 'completed_tasks'
    ]
    
    updates = {}
    for key, value in update_data.items():
        if key in allowed_fields and value is not None:
            if key in ['daily_words_enabled', 'notifications_enabled', 'adult_content', 'translator_enabled', 'blitz_enabled']:
                updates[key] = 1 if value else 0
            else:
                updates[key] = value
    
    if updates:
        update_user(current_user["id"], **updates)
    
    user = get_user_by_id(current_user["id"])
    fixed_user = fix_user_data(user)
    
    return {
        "id": fixed_user["id"],
        "username": fixed_user["username"],
        "email": fixed_user["email"],
        "current_level": fixed_user["current_level"],
        "current_day": fixed_user["current_day"],
        "completed_tasks": fixed_user["completed_tasks"],
        "daily_words_enabled": bool(fixed_user["daily_words_enabled"]),
        "notifications_enabled": bool(fixed_user["notifications_enabled"]),
        "translator_enabled": bool(fixed_user.get("translator_enabled", 1)),
        "blitz_enabled": bool(fixed_user.get("blitz_enabled", 1)),
        "reminder_time": fixed_user["reminder_time"],
        "adult_content": bool(fixed_user.get("adult_content", 0)),
        "created_at": fixed_user["created_at"]
    }