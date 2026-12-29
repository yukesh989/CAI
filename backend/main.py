import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database.connection import init_db, SessionLocal
from app.database.seed_loader import seed_database
from app.routes import (
    auth, student, assessment, recommendations,
    careers, courses, roadmap, chat, admin
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("careerpath")


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting %s backend...", settings.APP_NAME)
    init_db()
    db = SessionLocal()
    try:
        seed_database(db)
    finally:
        db.close()
    yield
    logger.info("Shutting down %s backend...", settings.APP_NAME)


app = FastAPI(
    title=f"{settings.APP_NAME} API",
    description="AI-Based Career Recommendation Platform REST API powered by FastAPI, SQLAlchemy & Scikit-learn",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register all routers
app.include_router(auth.router)
app.include_router(student.router)
app.include_router(assessment.router)
app.include_router(recommendations.router)
app.include_router(careers.router)
app.include_router(courses.router)
app.include_router(roadmap.router)
app.include_router(chat.router)
app.include_router(admin.router)


@app.get("/")
def root():
    return {
        "name": settings.APP_NAME,
        "tagline": "Discover Your Potential. Build Your Future.",
        "status": "running",
        "database_mode": "sqlite" if settings.is_sqlite else "mysql",
        "docs_url": "/api/docs",
    }


@app.get("/api/health")
def health():
    return {"status": "ok", "service": settings.APP_NAME}
