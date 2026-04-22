from app.auth.models import User
from app.auth.utils.responses import ApiResponse
from flask import Blueprint
from flask_login import  login_required

employee_bp = Blueprint('empl_id_auth', __name__)

@employee_bp.route('/<int:employee_id>', methods=['GET'])
@login_required
def get_employee(employee_id):
    # Requires a class method in User model or a Repo call
    employee = User.query.get(employee_id) 
    if not employee:
        return ApiResponse("error", "Employee not found.", code=404).to_json()
    
    # Manual dict conversion if Marshmallow ain't added yet
    data = {
        "id": employee.id,
        "first_name": employee.first_name,
        "last_name": employee.last_name,
        "role": employee.role.name
        
    }
    return ApiResponse("success", "Employee retrieved", data=data).to_json()