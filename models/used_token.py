from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime, timezone
from models.user import Base


class UsedToken(Base):
    __tablename__ = 'used_tokens'

    id = Column(Integer, primary_key=True)
    jti = Column(String, unique=True, nullable=False)
    used_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
