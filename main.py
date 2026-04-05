import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded

from config.env import validate_env
validate_env()

from models import Base
from config.database import engine
from config.rate_limit import limiter
from config.error_handler import sqlalchemy_error_handler, generic_error_handler
from sqlalchemy.exc import SQLAlchemyError

from features.auth.cadastro.endpoint import router as cadastro_router
from features.auth.login.endpoint import router as login_router
from features.auth.refresh.endpoint import router as refresh_router
from features.auth.logout.endpoint import router as logout_router
from features.auth.me.endpoint import router as me_router
from features.auth.change_password.endpoint import router as change_password_router
from features.auth.verify_email.endpoint import router as verify_email_router
from features.auth.forgot_password.endpoint import router as forgot_password_router
from features.auth.reset_password.endpoint import router as reset_password_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

app.add_exception_handler(SQLAlchemyError, sqlalchemy_error_handler)
app.add_exception_handler(Exception, generic_error_handler)

app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("CORS_ORIGINS", "").split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(cadastro_router)
app.include_router(login_router)
app.include_router(refresh_router)
app.include_router(logout_router)
app.include_router(me_router)
app.include_router(change_password_router)
app.include_router(verify_email_router)
app.include_router(forgot_password_router)
app.include_router(reset_password_router)
