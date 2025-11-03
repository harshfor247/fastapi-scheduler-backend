from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routers import jobs as jobs_router
from app.core.config import settings


app = FastAPI(title="Scheduler Service", version="1.0.0")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(jobs_router.router)


@app.on_event("startup")
async def startup_event():
    # Place to initialize scheduler, connections, metrics
    pass


@app.get("/healthz")
async def healthz():
    return {"status": "ok"}