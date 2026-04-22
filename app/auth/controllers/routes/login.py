
from app.auth.utils.validators.user_validator import validate_login
from app.auth.utils.responses import ApiResponse
from flask import request,session,Blueprint

login_bp = Blueprint('login_auth', __name__)

@login_bp.route('/login', methods=['POST'])
def login():
    data =request.get_json()

    if not data:
        return ApiResponse("error", "Request body must be JSON", code=415).to_json()

    errors = validate_login(data)
    if errors:
        return ApiResponse("error", errors[0], code=400).to_json()

    from app.auth.services.auth_service import AuthService

    entry = data.get('username') or data.get('email')
    password = data.get('password')

    result = AuthService.validate_login(entry, password)


    if result["success"]:
        user = result["user"]

        session['user_id'] = user.id

        return ApiResponse(
            status = "success",
            message=f"Welcome back, {user.username}",
            data={
                "id": user.id,
                "username": user.username,
                "role": user.role.name,
                "email": user.email
                 },
            code=200
        ).to_json()

    return ApiResponse("unauthorized", result.get("message", "Invalid credentials")).to_json()