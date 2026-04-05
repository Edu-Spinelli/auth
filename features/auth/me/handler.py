def handle(token_data: dict):
    return {
        "message": "Autenticado",
        "user_id": int(token_data["sub"]),
        "email": token_data["email"],
    }
