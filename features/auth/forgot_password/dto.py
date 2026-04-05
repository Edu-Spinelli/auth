from pydantic import BaseModel, EmailStr


class ForgotPasswordCommand(BaseModel):
    email: EmailStr


class ForgotPasswordResponse(BaseModel):
    message: str
