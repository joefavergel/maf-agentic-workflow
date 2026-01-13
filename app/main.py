import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import api_router
from app.debugger import initialize_service_debugger_if_needed
from app.logging import logger


def create_application() -> FastAPI:
    application = FastAPI()
    if os.getenv("DEBUG") == "True":
        initialize_service_debugger_if_needed()
    application.include_router(api_router)
    logger.info("Application created successfully.")
    return application


app = create_application()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
