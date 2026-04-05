from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from config.database import get_session
from config.rate_limit import limiter
from features.auth.cadastro.dto import CadastroCommand, CadastroResponse
from features.auth.cadastro.handler import handle

router = APIRouter()


@router.post("/cadastro", response_model=CadastroResponse)
@limiter.limit("3/minute")
def cadastro(request: Request, command: CadastroCommand, session: Session = Depends(get_session)):
    return handle(session, command)
