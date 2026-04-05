import os
from fastapi import HTTPException
from sqlalchemy.orm import Session

from models import User
from config.password import ph
from features.auth.cadastro.validator import validate_password
from config.jwt import create_email_verification_token
from config.email import send_email


def handle(session: Session, command):
    validate_password(command.password)

    existing = session.query(User).filter(User.email == command.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email ja cadastrado")

    password_hash = ph.hash(command.password + os.getenv("HASH_PEPPER"))
    user = User(email=command.email, password_hash=password_hash)

    session.add(user)
    session.commit()

    token = create_email_verification_token(user.id)
    verification_link = f"{os.getenv('FRONTEND_URL')}/verify-email?token={token}"

    try:
        send_email(
            to=user.email,
            subject="Verifique seu email",
            html=f"<h2>Bem-vindo!</h2><p>Clique no link abaixo para verificar seu email:</p><a href='{verification_link}'>Verificar email</a><p>Este link expira em 24 horas.</p>",
        )
    except Exception:
        pass

    return {"message": "Usuario cadastrado com sucesso. Verifique seu email."}
