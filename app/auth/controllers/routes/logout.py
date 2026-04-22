
from flask import Blueprint,session
from flask_login import login_required,logout_user
from app.auth.utils.responses import ApiResponse

logout_bp = Blueprint('log_out_auth', __name__)

@logout_bp.route('/logout', methods=['POST'])
@login_required
def logout():
    logout_user()  # Flask-Login function to log the user out
    session.pop('user_id', None)  
    return ApiResponse("success", "Logged out successfully.", code=200).to_json()
