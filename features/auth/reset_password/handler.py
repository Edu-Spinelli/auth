import os
from fastapi import HTTPException
from sqlalchemy.orm import Session

from models import User, UsedToken, RefreshToken
from config.jwt import decode_password_reset_token
from config.password import ph
from features.auth.cadastro.validator import validate_password


def handle(session: Session, command):
    payload = decode_password_reset_token(command.token)
    user_id = int(payload["sub"])
    jti = payload["jti"]

    existing = session.query(UsedToken).filter(UsedToken.jti == jti).first()
    if existing:
        raise HTTPException(status_code=400, detail="Este link ja foi utilizado")

    user = session.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuario nao encontrado")

    validate_password(command.new_password)

    user.password_hash = ph.hash(command.new_password + os.getenv("HASH_PEPPER"))

    session.query(RefreshToken).filter(
        RefreshToken.user_id == user.id,
        RefreshToken.revoked == False,
    ).update({"revoked": True})

    session.add(UsedToken(jti=jti))
    session.commit()

    return {"message": "Senha redefinida com sucesso"}
