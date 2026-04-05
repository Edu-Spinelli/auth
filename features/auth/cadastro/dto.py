from pydantic import BaseModel, EmailStr


class CadastroCommand(BaseModel):
    email: EmailStr
    password: str


class CadastroResponse(BaseModel):
    message: str
