from functools import wraps
from flask_login import current_user
from app.auth.utils.responses import ApiResponse

def role_required(*roles):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated :
                return ApiResponse(
                    status="error",
                    message="Authentication required.",
                    code=401 # Unauthorized
                ).to_json()
            
            user_role = current_user.role.name.lower()
            allowed_roles = [role.lower() for role in roles]
            
            if user_role not in allowed_roles:
                return ApiResponse(
                    status="error",
                    message="You do not have permission to access this resource.",
                    code=403 # Forbidden
                ).to_json()
            return f(*args, **kwargs)
        return decorated_function
    return decorator