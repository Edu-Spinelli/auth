from fastapi import APIRouter, Depends

from config.jwt import decode_access_token
from features.auth.me.dto import MeResponse
from features.auth.me.handler import handle

router = APIRouter()


@router.get("/me", response_model=MeResponse)
def me(token_data: dict = Depends(decode_access_token)):
    return handle(token_data)
