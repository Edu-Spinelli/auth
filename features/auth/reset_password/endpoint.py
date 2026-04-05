from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from config.database import get_session
from features.auth.reset_password.dto import ResetPasswordCommand, ResetPasswordResponse
from features.auth.reset_password.handler import handle

router = APIRouter()


@router.post("/reset-password", response_model=ResetPasswordResponse)
def reset_password(command: ResetPasswordCommand, session: Session = Depends(get_session)):
    return handle(session, command)
