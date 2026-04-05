import os
from sqlalchemy.orm import Session

from models import User
from config.jwt import create_password_reset_token
from config.email import send_email

GENERIC_MESSAGE = "Se o email estiver cadastrado, voce recebera um link para redefinir sua senha."


def handle(session: Session, command):
    user = session.query(User).filter(User.email == command.email).first()

    if not user:
        return {"message": GENERIC_MESSAGE}

    token = create_password_reset_token(user.id)
    reset_link = f"{os.getenv('FRONTEND_URL')}/reset-password?token={token}"

    try:
        send_email(
            to=user.email,
            subject="Redefinir senha",
            html=f"<h2>Redefinicao de senha</h2><p>Clique no link abaixo para redefinir sua senha:</p><a href='{reset_link}'>Redefinir senha</a><p>Este link expira em 30 minutos.</p>",
        )
    except Exception:
        pass

    return {"message": GENERIC_MESSAGE}
