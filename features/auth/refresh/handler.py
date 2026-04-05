from fastapi import HTTPException
from sqlalchemy.orm import Session

from models import User, RefreshToken
from config.jwt import create_access_token, create_refresh_token, decode_refresh_token


def handle(session: Session, command):
    payload = decode_refresh_token(command.refresh_token)
    user_id = int(payload["sub"])

    stored_token = session.query(RefreshToken).filter(
        RefreshToken.token == command.refresh_token
    ).first()

    if not stored_token:
        raise HTTPException(status_code=401, detail="Token nao encontrado")

    if stored_token.revoked:
        session.query(RefreshToken).filter(
            RefreshToken.user_id == user_id,
            RefreshToken.revoked == False,
        ).update({"revoked": True})
        session.commit()
        raise HTTPException(status_code=401, detail="Token reutilizado. Todos os tokens foram revogados")

    stored_token.revoked = True
    session.commit()

    user = session.query(User).filter_by(id=user_id).first()
    if not user:
        raise HTTPException(status_code=401, detail="Usuario nao encontrado")

    new_access_token = create_access_token(user.id, user.email)
    new_refresh_token, expires_at = create_refresh_token(user.id)

    new_stored_token = RefreshToken(
        user_id=user.id,
        token=new_refresh_token,
        expires_at=expires_at,
    )
    session.add(new_stored_token)
    session.commit()

    return {
        "access_token": new_access_token,
        "refresh_token": new_refresh_token,
        "token_type": "bearer",
    }
