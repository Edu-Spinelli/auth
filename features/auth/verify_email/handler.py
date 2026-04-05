from fastapi import HTTPException
from sqlalchemy.orm import Session

from models import User
from config.jwt import decode_email_verification_token


def handle(session: Session, token: str):
    payload = decode_email_verification_token(token)
    user_id = int(payload["sub"])

    user = session.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuario nao encontrado")

    if user.email_verified:
        return {"message": "Email ja verificado"}

    user.email_verified = True
    session.commit()

    return {"message": "Email verificado com sucesso"}
