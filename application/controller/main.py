from fastapi import FastAPI

from application.controller.chat import build_chat_router
from dao.session_dao import SessionDAO
from entity.response import HealthResponse


def register_routes(app: FastAPI, dao: SessionDAO) -> None:
    app.include_router(build_chat_router(dao))

    @app.get("/healthz", response_model=HealthResponse)
    async def healthz() -> HealthResponse:
        return HealthResponse(status="ok")
