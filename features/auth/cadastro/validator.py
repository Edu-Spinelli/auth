import hashlib
import httpx
from fastapi import HTTPException

MIN_LENGTH = 8
MAX_LENGTH = 128


def check_pwned_password(password: str) -> int:
    sha1 = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
    prefix = sha1[:5]
    suffix = sha1[5:]

    try:
        response = httpx.get(
            f"https://api.pwnedpasswords.com/range/{prefix}",
            timeout=3.0,
        )
    except httpx.RequestError:
        return 0

    for line in response.text.splitlines():
        hash_suffix, count = line.split(":")
        if hash_suffix == suffix:
            return int(count)

    return 0


def validate_password(password: str):
    if len(password) < MIN_LENGTH:
        raise HTTPException(status_code=400, detail=f"Senha deve ter no minimo {MIN_LENGTH} caracteres")

    if len(password) > MAX_LENGTH:
        raise HTTPException(status_code=400, detail=f"Senha deve ter no maximo {MAX_LENGTH} caracteres")

    times_pwned = check_pwned_password(password)
    if times_pwned > 0:
        raise HTTPException(
            status_code=400,
            detail=f"Essa senha ja apareceu em {times_pwned} vazamentos de dados. Escolha outra senha.",
        )
