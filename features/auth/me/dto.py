from pydantic import BaseModel


class MeResponse(BaseModel):
    message: str
    user_id: int
    email: str
