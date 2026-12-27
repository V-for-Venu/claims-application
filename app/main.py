from contextlib import asynccontextmanager
from pathlib import Path
from time import perf_counter
from typing import Annotated
from uuid import UUID, uuid4

from api.routers import master_router as router
from constants import fastClaims_description as description
from constants import tags_metadata
from core.exceptions import add_exception_handler
from fastapi import Depends, FastAPI, Request, Response

# from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from rich import panel, print
from scalar_fastapi import get_scalar_api_reference
from utils import add_log


@asynccontextmanager
async def lifespan_handler(app: FastAPI):
    print(panel.Panel("...Server Started...", border_style="green"))
    yield
    print(panel.Panel("...Server Stopped...", border_style="red"))


app = FastAPI(
    lifespan=lifespan_handler,
    title="FastClaims Application",
    description=description,
    docs_url="/docs",
    redoc_url=None,
    version="0.1.0",
    openapi_tags=tags_metadata,
)
app.include_router(router=router)

add_exception_handler(app)


@app.middleware("http")
async def custom_middleware(request: Request, call_next):

    start = perf_counter()
    response: Response = await call_next(request)
    end = perf_counter()

    time_taken = round(end - start, 2)

    add_log(
        f"{request.method} {request.url} ({response.status_code}) {time_taken}ms \n"
    )

    return response


# Middleware No Longer Required
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:5500"],
#     allow_methods=["*"],
#     allow_headers=["*"],
# )


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/scalar")
async def scalar_html():
    return get_scalar_api_reference(openapi_url=app.openapi_url)


def gen_uuid():
    return uuid4()


@app.get("/")
async def root(id: Annotated[UUID, Depends(gen_uuid)]):
    return {"detail": str(id)}


@app.get("/ui", include_in_schema=False)
async def serve_frontend():
    return FileResponse(Path(__file__).resolve().parent / "index.html")
