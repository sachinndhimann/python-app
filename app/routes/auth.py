from flask import Blueprint, request
from flask_jwt_extended import create_access_token
from app.services.auth_service import AuthService

bp = Blueprint("auth", __name__, url_prefix="/api/auth")

@bp.post("/login")
def login():
    data = request.json
    user = AuthService.authenticate(data["username"], data["password"])
    if not user:
        return {"error": "invalid credentials"}, 401

    token = create_access_token(
        identity=user.id,
        additional_claims={"role": user.role}
    )
    return {"access_token": token}
