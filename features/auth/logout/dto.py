from pydantic import BaseModel


class LogoutCommand(BaseModel):
    refresh_token: str


class LogoutResponse(BaseModel):
    message: str
