from flask import Blueprint

from .employee import employee_bp
from .admin import admin_bp

auth_bp = Blueprint("employee_auth", __name__)

auth_bp.register_blueprint(employee_bp)
auth_bp.register_blueprint(admin_bp)