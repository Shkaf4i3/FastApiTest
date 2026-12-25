from logging import basicConfig, INFO, getLogger

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from uvicorn import run

from .utils import lifespan
from .routes import users_router, admin_router


API_DESCRIPTION = "FastAPI Test Crud"
API_META_TAGS = [
    {
        "name": "Users Router",
        "description": "Operations with Users.",
    },
    {
        "name": "Admins Router",
        "description": "Authentication for Admins",
    },
]
logger = getLogger(name=__name__)


app = FastAPI(
    lifespan=lifespan,
    docs_url="/",
    redoc_url=None,
    description=API_DESCRIPTION,
    openapi_tags=API_META_TAGS,
)


app.router.prefix = "/api/v1"
app.include_router(router=users_router)
app.include_router(router=admin_router)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    logger.warning("Request body: %s", await request.body())
    logger.error("Validation error: %s", exc.errors())
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={"detail": exc.errors()},
    )


if __name__ == "__main__":
    basicConfig(
        level=INFO,
        datefmt=r"%Y-%m-%d %H:%M:%S",
        format=r"[%(asctime)s.%(msecs)03d] %(module)10s:%(lineno)-3d %(levelname)-7s - %(message)s",
    )
    run(app=app, host="127.0.0.1", port=8000)
