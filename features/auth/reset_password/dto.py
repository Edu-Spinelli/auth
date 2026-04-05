from pydantic import BaseModel


class ResetPasswordCommand(BaseModel):
    token: str
    new_password: str


class ResetPasswordResponse(BaseModel):
    message: str
