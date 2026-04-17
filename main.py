from fastapi import FastAPI

from application.controller.main import register_routes
from conf.app import get_settings
from dao.session_dao import SessionDAO


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title=settings.app_name, version="0.1.0")

    dao = SessionDAO(settings.db_path)
    dao.initialize()
    register_routes(app, dao)
    return app


app = create_app()
