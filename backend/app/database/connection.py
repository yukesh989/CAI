import os
import logging
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config import settings

logger = logging.getLogger("careerpath.db")

db_url = settings.DATABASE_URL
connect_args = {}

if db_url.startswith("sqlite"):
    # Resolve relative sqlite path cleanly (use writable /tmp on Vercel serverless)
    if db_url.startswith("sqlite:///./"):
        rel_path = db_url.replace("sqlite:///./", "")
        if os.getenv("VERCEL"):
            abs_path = os.path.join("/tmp", os.path.basename(rel_path)).replace("\\", "/")
            logger.warning(
                "Using ephemeral SQLite path %s on Vercel. Set DATABASE_URL to a persistent MySQL database for production.",
                abs_path,
            )
        else:
            backend_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
            abs_path = os.path.join(backend_dir, rel_path).replace("\\", "/")
        db_url = f"sqlite:///{abs_path}"
    connect_args = {"check_same_thread": False}
    engine = create_engine(db_url, connect_args=connect_args, future=True)

    @event.listens_for(engine, "connect")
    def _set_sqlite_pragma(dbapi_connection, connection_record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()
else:
    engine = create_engine(
        db_url,
        pool_pre_ping=True,
        pool_recycle=3600,
        future=True,
    )

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, future=True)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    from app.models import models  # noqa: F401
    Base.metadata.create_all(bind=engine)
    logger.info("Database schema verified (%s)", "SQLite" if settings.is_sqlite else "MySQL")
