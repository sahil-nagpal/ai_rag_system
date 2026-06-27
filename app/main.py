from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
# Route imports
from app.services.worker_service.worker import WorkerService
from app.routes.health import router as health_router
from app.routes.news import router as news_router
from app.routes.research import router as research_router
# from app.routes.market import router as market_router


app = FastAPI(
    title="AI Trading Research Assistant",
    description="Finance RAG + AI Research Backend",
    version="1.0.0"
)


# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # change later for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Register Routes
app.include_router(health_router)
app.include_router(news_router)
app.include_router(research_router)
# app.include_router(market_router)


@app.get("/")
async def root():
    return {
        "message": "AI Trading Research Assistant Backend Running"
    }

@app.get("/run_task")
async def run_task():
    worker = WorkerService()
    await worker.run_worker()
    return {
        "success":True,
    }