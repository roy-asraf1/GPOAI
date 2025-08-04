"""
Entry point for the GPOAI backend service.

This module creates the FastAPI application, registers API routers
and configures cross origin resource sharing (CORS) for local
development. The application exposes endpoints for managing Group
Policy Objects (GPOs) and interacts with a local AI engine to
generate policies from natural language prompts.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .api import gpo_parse, merge, history, reports
from .utils.logger import get_logger

logger = get_logger(__name__)


def create_app() -> FastAPI:
    """Instantiate and configure the FastAPI application."""
    app = FastAPI(title="GPOAI Backend", version="0.1.0")

    # Allow requests from any origin during development. In production
    # this should be restricted to trusted hosts.
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Register routers. Each router defines a subset of the API
    # functionality under a common prefix. The prefix '/gpo' is used
    # to group all GPO related endpoints together.
    app.include_router(gpo_parse.router, prefix="/gpo", tags=["gpo"])
    app.include_router(merge.router, prefix="/gpo", tags=["gpo"])
    app.include_router(history.router, prefix="/gpo", tags=["gpo"])
    app.include_router(reports.router, prefix="/gpo", tags=["gpo"])

    # Authentication routes
    from .api import auth
    app.include_router(auth.router, tags=["auth"])

    @app.get("/")
    async def read_root():
        """Health check endpoint for load balancers and uptime checks."""
        logger.debug("Health check requested")
        return {"message": "GPOAI backend running"}

    return app


app = create_app()