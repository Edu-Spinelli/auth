from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from config.database import get_session
from features.auth.verify_email.dto import VerifyEmailResponse
from features.auth.verify_email.handler import handle

router = APIRouter()


@router.get("/verify-email", response_model=VerifyEmailResponse)
def verify_email(token: str, session: Session = Depends(get_session)):
    return handle(session, token)
