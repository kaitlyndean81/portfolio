
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.analytics import router as analytics_router
from app.api.article_versions import router as article_versions_router
from app.api.articles import router as articles_router
from app.api.categories import router as categories_router
from app.api.notifications import router as notifications_router
from app.api.publishing_history import router as publishing_history_router
from app.api.tags import router as tags_router
from app.core.config import settings
from app.database.connection import SessionLocal
from app.services.article_service import purge_expired_articles


@asynccontextmanager
async def lifespan(app: FastAPI):
    db = SessionLocal()

    try:
        purge_expired_articles(db)
    finally:
        db.close()

    yield


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="A private API for managing and publishing articles.",
    debug=settings.DEBUG,
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(articles_router)
app.include_router(categories_router)
app.include_router(tags_router)
app.include_router(article_versions_router)
app.include_router(publishing_history_router)
app.include_router(notifications_router)
app.include_router(analytics_router)


@app.get("/")
def root():
    return {
        "message": f"Welcome to your {settings.APP_NAME}!",
        "status": "running",
    }
659 