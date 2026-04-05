from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from config.database import get_session
from config.jwt import decode_access_token
from config.rate_limit import limiter
from features.auth.logout.dto import LogoutCommand, LogoutResponse
from features.auth.logout.handler import handle

router = APIRouter()


@router.post("/logout", response_model=LogoutResponse)
@limiter.limit("10/minute")
def logout(
    request: Request,
    command: LogoutCommand,
    session: Session = Depends(get_session),
    token_data: dict = Depends(decode_access_token),
):
    return handle(session, command)
