import os
import uuid
import jwt
from datetime import datetime, timedelta, timezone
from fastapi import HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

security = HTTPBearer()

ACCESS_TOKEN_EXPIRE_MINUTES = 15
REFRESH_TOKEN_EXPIRE_DAYS = 7


def create_access_token(user_id: int, email: str) -> str:
    payload = {
        "sub": str(user_id),
        "email": email,
        "type": "access",
        "jti": str(uuid.uuid4()),
        "exp": datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, os.getenv("SECRET_KEY"), algorithm="HS256")


def create_refresh_token(user_id: int) -> tuple[str, datetime]:
    expires_at = datetime.now(timezone.utc) + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    payload = {
        "sub": str(user_id),
        "type": "refresh",
        "jti": str(uuid.uuid4()),
        "exp": expires_at,
        "iat": datetime.now(timezone.utc),
    }
    token = jwt.encode(payload, os.getenv("REFRESH_SECRET_KEY"), algorithm="HS256")
    return token, expires_at


def decode_access_token(credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    token = credentials.credentials
    try:
        payload = jwt.decode(token, os.getenv("SECRET_KEY"), algorithms=["HS256"])
        if payload.get("type") != "access":
            raise HTTPException(status_code=401, detail="Token invalido")
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expirado")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Token invalido")


def create_email_verification_token(user_id: int) -> str:
    payload = {
        "sub": str(user_id),
        "type": "email_verification",
        "jti": str(uuid.uuid4()),
        "exp": datetime.now(timezone.utc) + timedelta(hours=24),
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, os.getenv("SECRET_KEY"), algorithm="HS256")


def decode_email_verification_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, os.getenv("SECRET_KEY"), algorithms=["HS256"])
        if payload.get("type") != "email_verification":
            raise HTTPException(status_code=400, detail="Token invalido")
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=400, detail="Link de verificacao expirado")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=400, detail="Token invalido")


def create_password_reset_token(user_id: int) -> str:
    payload = {
        "sub": str(user_id),
        "type": "password_reset",
        "jti": str(uuid.uuid4()),
        "exp": datetime.now(timezone.utc) + timedelta(minutes=30),
        "iat": datetime.now(timezone.utc),
    }
    return jwt.encode(payload, os.getenv("SECRET_KEY"), algorithm="HS256")


def decode_password_reset_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, os.getenv("SECRET_KEY"), algorithms=["HS256"])
        if payload.get("type") != "password_reset":
            raise HTTPException(status_code=400, detail="Token invalido")
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=400, detail="Link de redefinicao expirado")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=400, detail="Token invalido")


def decode_refresh_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, os.getenv("REFRESH_SECRET_KEY"), algorithms=["HS256"])
        if payload.get("type") != "refresh":
            raise HTTPException(status_code=401, detail="Token invalido")
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Refresh token expirado")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Refresh token invalido")
