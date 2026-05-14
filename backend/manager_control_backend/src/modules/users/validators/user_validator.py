from src.shared.errors.app_error import AppError


def validate_user_name(name: str) -> None:
    if not name or len(name.strip()) < 3:
        raise AppError("User name must have at least 3 characters.")


def validate_password(password: str) -> None:
    if not password or len(password) < 8:
        raise AppError("Password must have at least 8 characters.")
