"""Shared SQLite database used by both the internal portal and the merchant portal."""
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

SHARED_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.environ.get("FOODICS_SUBS_DB", os.path.join(SHARED_DIR, "subscriptions.db"))

engine = create_engine(
    f"sqlite:///{DB_PATH}",
    connect_args={"check_same_thread": False},
)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()


def get_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
