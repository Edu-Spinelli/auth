import os
from dotenv import load_dotenv

load_dotenv()

REQUIRED_VARS = [
    "DB_HOST",
    "DB_PORT",
    "DB_NAME",
    "DB_USER",
    "DB_PASSWORD",
    "SECRET_KEY",
    "REFRESH_SECRET_KEY",
    "HASH_PEPPER",
    "CORS_ORIGINS",
    "APP_URL",
    "FRONTEND_URL",
    "RESEND_API_KEY",
    "RESEND_FROM_EMAIL",
]

MIN_SECRET_LENGTH = 32
SECRET_VARS = ["SECRET_KEY", "REFRESH_SECRET_KEY", "HASH_PEPPER"]


def validate_env():
    missing = [var for var in REQUIRED_VARS if not os.getenv(var)]

    if missing:
        raise RuntimeError(
            f"Variaveis de ambiente obrigatorias nao configuradas: {', '.join(missing)}. "
            f"Verifique o arquivo .env"
        )

    for var in SECRET_VARS:
        if len(os.getenv(var, "")) < MIN_SECRET_LENGTH:
            raise RuntimeError(
                f"{var} deve ter no minimo {MIN_SECRET_LENGTH} caracteres."
            )
