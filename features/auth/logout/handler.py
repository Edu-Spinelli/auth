from sqlalchemy.orm import Session

from models import RefreshToken


def handle(session: Session, command):
    stored_token = session.query(RefreshToken).filter(
        RefreshToken.token == command.refresh_token
    ).first()

    if stored_token and not stored_token.revoked:
        stored_token.revoked = True
        session.commit()

    return {"message": "Logout realizado com sucesso"}
