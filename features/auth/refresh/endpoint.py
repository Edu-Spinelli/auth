from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from config.database import get_session
from config.rate_limit import limiter
from features.auth.refresh.dto import RefreshCommand, TokenResponse
from features.auth.refresh.handler import handle

router = APIRouter()


@router.post("/refresh", response_model=TokenResponse)
@limiter.limit("10/minute")
def refresh(request: Request, command: RefreshCommand, session: Session = Depends(get_session)):
    return handle(session, command)
