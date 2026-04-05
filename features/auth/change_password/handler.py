import os
from fastapi import HTTPException
from sqlalchemy.orm import Session

from models import User, RefreshToken
from config.password import ph
from features.auth.cadastro.validator import validate_password


def handle(session: Session, user_id: int, command):
    user = session.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuario nao encontrado")

    try:
        ph.verify(user.password_hash, command.current_password + os.getenv("HASH_PEPPER"))
    except Exception:
        raise HTTPException(status_code=401, detail="Senha atual incorreta")

    validate_password(command.new_password)

    user.password_hash = ph.hash(command.new_password + os.getenv("HASH_PEPPER"))

    session.query(RefreshToken).filter(
        RefreshToken.user_id == user.id,
        RefreshToken.revoked == False,
    ).update({"revoked": True})

    session.commit()

    return {"message": "Senha alterada com sucesso"}
