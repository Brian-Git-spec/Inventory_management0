
from app.auth.utils.responses import ApiResponse
from app.auth.utils.validators.user_validator import validate_registration, validate_login, sanitize_register
from flask import Blueprint, request

register_bp = Blueprint('register_auth', __name__)

@register_bp.route('/register', methods=['POST'])
def register():
    # 1. Get JSON data from Postman
    user_data = request.get_json()
    if not user_data:
        return ApiResponse(
            status="error",
            message="Invalid JSON data.",
            code=400
        ).to_json() 
    
    # 2. Call Service Layer
    errors = validate_registration(user_data)

    # 3. Use OOP Response Object
    if not errors:
        from app.auth.services.auth_service import AuthService
        sanitized_data = sanitize_register(user_data)
        result = AuthService.register_user(sanitized_data)


        if result["success"]:
            return ApiResponse(
                status="success",
                message ="User registered successfully!",
                code = 201
                ).to_json()

        return ApiResponse("error", result.get("message", "Registration failed"), code=result.get("code", 400)).to_json()
            
    return ApiResponse(
        status="error",
        message = errors[0],
        code=400
    ).to_json()