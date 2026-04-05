from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from config.database import get_session
from config.jwt import decode_access_token
from features.auth.change_password.dto import ChangePasswordCommand, ChangePasswordResponse
from features.auth.change_password.handler import handle

router = APIRouter()


@router.post("/change-password", response_model=ChangePasswordResponse)
def change_password(
    command: ChangePasswordCommand,
    session: Session = Depends(get_session),
    token_data: dict = Depends(decode_access_token),
):
    return handle(session, int(token_data["sub"]), command)
