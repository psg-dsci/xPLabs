import os
from flask import g
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

Base = declarative_base()
_engine = None
_SessionLocal = None

def init_db(app):
    global _engine, _SessionLocal
    db_url = os.getenv("DB_URL", "postgresql+psycopg2://postgres:postgres@localhost:5432/xp")
    _engine = create_engine(db_url, pool_pre_ping=True)
    _SessionLocal = sessionmaker(bind=_engine, autoflush=False, autocommit=False)
    @app.teardown_appcontext
    def shutdown_session(exception=None):
        db = g.pop("db", None)
        if db is not None:
            db.close()

def get_db():
    from flask import g
    if "db" not in g:
        g.db = _SessionLocal()
    return g.db
