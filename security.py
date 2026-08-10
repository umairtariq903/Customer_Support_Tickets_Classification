from pwdlib import PasswordHash
from dotenv import load_dotenv
import os
from datetime import datetime, timedelta
from jose import jwt

password_hash = PasswordHash.recommended()
load_dotenv()



jwt_secret_key = os.getenv("JWT_SECRET_KEY", "customer-support-ticket-classification-secret-key")
jwt_algorithm = os.getenv("JWT_ALGORITHM", "HS256")
jwt_access_token_expire_minutes = int(os.getenv("JWT_ACCESS_TOKEN_EXPIRE_MINUTES", "30"))

def hash_password(password: str) -> str:
    """Hash a password using bcrypt."""
    return password_hash.hash(password)

def verify_password(password: str, hashed_password: str) -> bool:
    """Verify a password against a hashed password."""
    return password_hash.verify(password, hashed_password)

def create_access_token(data: dict) -> str:
    """Create a JWT access token."""
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=jwt_access_token_expire_minutes)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, jwt_secret_key, algorithm=jwt_algorithm)
    return encoded_jwt



