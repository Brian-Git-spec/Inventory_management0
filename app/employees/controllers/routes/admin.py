from flask import Blueprint,request
from flask_login import login_required,current_user
from app.auth.utils.responses import ApiResponse
from app.auth.utils.middleware.decorators import role_required
from app.auth.utils.validators.user_validator import validate_login

admin_bp = Blueprint('admin_auth', __name__)

@admin_bp.route('/admin/dashboard', methods=['GET'])
@login_required
@role_required('admin')
def admin_dashboard():
    data = request.get_json(silent= True) or {}

    requested_username = data.get('username')
    
    if requested_username and requested_username != current_user.username:
        return ApiResponse(
            status="error",
            message=f"Access denied. You are logged in as {current_user.username}, not {requested_username}.",
            code=403
        ).to_json()
        
        # 1. Check if password was even provided in the GET body
    # errors = validate_login(data)
    # if errors:
    #         return ApiResponse("error", errors[0], code=400).to_json()

       
    from werkzeug.security import check_password_hash
    password = data.get('password')

    if not password or  not check_password_hash(current_user.password, password):
     return ApiResponse(
            status="error",
            message="Valid credentials required to view dashboard.",
            code=401
        ).to_json()
     
    return ApiResponse(
        status="success",
        message=f"Welcome to the admin dashboard, {current_user.username}!",
        code=200
    ).to_json()



