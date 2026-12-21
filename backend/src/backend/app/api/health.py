from typing import Literal

from fastapi import APIRouter, Response, status
from pydantic import BaseModel
from sqlalchemy.exc import SQLAlchemyError
from sqlmodel import select

from backend.app.infrastructure.database import SessionDep

router = APIRouter(tags=["health"])


class HealthResponse(BaseModel):
    status: Literal["ok", "error"]
    database: Literal["ok", "unreachable"]


@router.get("/health", responses={503: {"model": HealthResponse}})
def health(session: SessionDep, response: Response) -> HealthResponse:
    try:
        session.exec(select(1))
    except SQLAlchemyError:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
        return HealthResponse(status="error", database="unreachable")
    return HealthResponse(status="ok", database="ok")
