from pydantic import BaseModel


class ChangePasswordCommand(BaseModel):
    current_password: str
    new_password: str


class ChangePasswordResponse(BaseModel):
    message: str
