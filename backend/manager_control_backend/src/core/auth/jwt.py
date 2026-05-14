from datetime import datetime, timedelta, timezone
from typing import Any

import jwt

from src.core.config.settings import settings


def create_access_token(data: dict[str, Any], expires_minutes: int = 60) -> str:
    payload = data.copy()

    expires_at = datetime.now(timezone.utc) + timedelta(minutes=expires_minutes)
    payload.update({"exp": expires_at})

    return jwt.encode(
        payload,
        settings.jwt_secret_key,
        algorithm=settings.jwt_algorithm,
    )
