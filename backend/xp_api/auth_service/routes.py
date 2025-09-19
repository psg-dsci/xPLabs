import os, datetime, jwt
from flask import request, jsonify, make_response
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy.exc import IntegrityError
from ..models import User
from ..db import get_db
from . import bp

JWT_ALG = "HS256"
SECRET = os.getenv("FLASK_SECRET", "dev-secret")
TTL_MIN = int(os.getenv("JWT_TTL_MIN", 60))
COOKIE_NAME = "jwt"

def make_token(user_id: int, ttl_min: int = TTL_MIN):
    now = datetime.datetime.utcnow()
    payload = {"sub": str(user_id), "iat": now, "exp": now + datetime.timedelta(minutes=ttl_min)}
    return jwt.encode(payload, SECRET, algorithm=JWT_ALG)

def decode_token(token: str):
    return jwt.decode(token, SECRET, algorithms=[JWT_ALG])

def set_jwt_cookie(resp, token: str):
    resp.set_cookie(
        COOKIE_NAME, token,
        httponly=True, samesite="Lax",
        secure=bool(os.getenv("COOKIE_SECURE", "0") == "1"),
        max_age=TTL_MIN * 60, path="/"
    )
    return resp

def get_user_from_request():
    token = request.cookies.get(COOKIE_NAME)
    if not token:
        auth = request.headers.get("Authorization", "")
        if auth.lower().startswith("bearer "):
            token = auth.split(" ", 1)[1].strip()
    if not token:
        return None
    try:
        payload = decode_token(token)
    except jwt.InvalidTokenError:
        return None
    user_id = int(payload.get("sub", "0") or 0)
    db = get_db()
    return db.query(User).get(user_id)

@bp.post("/signup")
def signup():
    body = request.get_json(silent=True) or {}
    email = (body.get("email") or "").strip().lower()
    password = body.get("password") or ""
    if not email or not password or len(password) < 8:
        return jsonify({"message": "Invalid email or password"}), 400
    db = get_db()
    user = User(email=email, password_hash=generate_password_hash(password))
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        return jsonify({"message": "Email already registered"}), 409
    token = make_token(user.id)
    resp = make_response(jsonify({"token": token}))
    return set_jwt_cookie(resp, token), 201

@bp.post("/login")
def login():
    body = request.get_json(silent=True) or {}
    email = (body.get("email") or "").strip().lower()
    password = body.get("password") or ""
    db = get_db()
    user = db.query(User).filter(User.email == email).first()
    if not user or not check_password_hash(user.password_hash, password):
        return jsonify({"message": "Invalid credentials"}), 401
    token = make_token(user.id)
    resp = make_response(jsonify({"token": token}))
    return set_jwt_cookie(resp, token), 200

@bp.get("/me")
def me():
    user = get_user_from_request()
    if not user:
        return jsonify({"message": "Unauthorized"}), 401
    return jsonify({"id": user.id, "email": user.email, "created_at": str(user.created_at)})
