from src.modules.users.dto.create_user_dto import CreateUserDTO
from src.modules.users.validators.user_validator import (
    validate_password,
    validate_user_name,
)


def create_user(dto: CreateUserDTO) -> dict[str, str]:
    validate_user_name(dto.name)
    validate_password(dto.password)

    return {
        "status": "created",
        "message": "User creation flow is ready to be implemented.",
    }
