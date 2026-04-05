import os
from fastapi import HTTPException
from sqlalchemy.orm import Session

from models import User, RefreshToken
from config.password import ph
from config.jwt import create_access_token, create_refresh_token


def handle(session: Session, command):
    user = session.query(User).filter(User.email == command.email).first()
    if not user:
        raise HTTPException(status_code=401, detail="Email ou senha incorretos")

    try:
        ph.verify(user.password_hash, command.password + os.getenv("HASH_PEPPER"))
    except Exception:
        raise HTTPException(status_code=401, detail="Email ou senha incorretos")

    if not user.email_verified:
        raise HTTPException(status_code=403, detail="Email nao verificado. Verifique sua caixa de entrada.")

    access_token = create_access_token(user.id, user.email)
    refresh_token, expires_at = create_refresh_token(user.id)

    stored_token = RefreshToken(
        user_id=user.id,
        token=refresh_token,
        expires_at=expires_at,
    )
    session.add(stored_token)
    session.commit()

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
    }
