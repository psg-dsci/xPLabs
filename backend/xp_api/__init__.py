import os, datetime
from flask import Flask
from flask_cors import CORS
from .db import init_db, _engine, Base

def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.getenv("FLASK_SECRET", "dev-secret")
    app.config["JWT_TTL_MIN"] = int(os.getenv("JWT_TTL_MIN", 60))

    init_db(app)
    Base.metadata.create_all(bind=_engine)

    CORS(app, supports_credentials=True,
         resources={r"/*": {"origins": os.getenv("CORS_ORIGINS", "http://localhost:3000")}})

    @app.get("/healthz")
    def health():
        return {"ok": True, "ts": datetime.datetime.utcnow().isoformat()}

    from .auth_service import bp as auth_bp
    app.register_blueprint(auth_bp, url_prefix="/v1/auth")
    return app

app = create_app()
