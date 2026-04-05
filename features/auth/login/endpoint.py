from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from config.database import get_session
from config.rate_limit import limiter
from features.auth.login.dto import LoginCommand, TokenResponse
from features.auth.login.handler import handle

router = APIRouter()


@router.post("/login", response_model=TokenResponse)
@limiter.limit("5/minute")
def login(request: Request, command: LoginCommand, session: Session = Depends(get_session)):
    return handle(session, command)
