from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from config.database import get_session
from config.rate_limit import limiter
from features.auth.forgot_password.dto import ForgotPasswordCommand, ForgotPasswordResponse
from features.auth.forgot_password.handler import handle

router = APIRouter()


@router.post("/forgot-password", response_model=ForgotPasswordResponse)
@limiter.limit("3/minute")
def forgot_password(request: Request, command: ForgotPasswordCommand, session: Session = Depends(get_session)):
    return handle(session, command)
