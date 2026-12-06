from datetime import UTC, datetime

from fastapi import APIRouter

from app.core.config import settings

router = APIRouter()


@router.get("/health")
def health() -> dict[str, object]:
    return {
        "status": "ok",
        "service": "clinical-intelligence-backend",
        "version": settings.app_version,
        "mcp": {},
        "checked_at": datetime.now(UTC).isoformat(),
    }
