from fastapi import FastAPI
from contextlib import asynccontextmanager

from .database.db import init_db

from .routes.plan import router as plan_router
from .routes.research import router as research_router
from .routes.verify import router as verify_router
from .routes.report import router as report_router
from .routes.agent import router as agent_router
from .routes.stream import router as stream_router
from .routes.database import router as db_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()

    yield
    print("Application shutdown")

app = FastAPI(
    lifespan=lifespan,
    title="Research Agent"
    )

app.include_router(plan_router, tags=["plan"])
app.include_router(research_router, tags=["research"])
app.include_router(verify_router, tags=["verify"])
app.include_router(report_router, tags=["report"])
app.include_router(agent_router, tags=["agent"])
app.include_router(stream_router, tags=["agent"])
app.include_router(db_router, tags=["database"])


@app.get("/")
async def read_root():
    return {"message": "Backend for Research Agent is running"}