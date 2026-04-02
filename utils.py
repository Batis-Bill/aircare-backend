import hashlib
import jwt
import datetime

SECRET_KEY = "aircare_secret_key"
ALGORITHM = "HS256"


# 🔐 HASH PASSWORD
def hash_password(password: str):
    return hashlib.sha256(password.encode()).hexdigest()


# 🔐 VERIFY PASSWORD
def verify_password(password: str, hashed: str):
    return hash_password(password) == hashed


# 🔐 CREATE ACCESS TOKEN
def create_access_token(data: dict):
    payload = data.copy()
    payload["exp"] = datetime.datetime.utcnow() + datetime.timedelta(minutes=30)
    payload["type"] = "access"
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


# 🔐 CREATE REFRESH TOKEN
def create_refresh_token(data: dict):
    payload = data.copy()
    payload["exp"] = datetime.datetime.utcnow() + datetime.timedelta(days=7)
    payload["type"] = "refresh"
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


# 🔐 DECODE TOKEN
def decode_token(token: str):
    return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])