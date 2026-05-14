from fastapi import FastAPI

from src.routers.api_router import api_router


def create_app() -> FastAPI:
    app = FastAPI(title="Vylyv SaaS Backend")
    app.include_router(api_router)
    return app


app = create_app()
