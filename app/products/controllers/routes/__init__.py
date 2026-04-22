from flask import Blueprint

from .product import admin_bp

auth_bp = Blueprint("product_auth", __name__)

auth_bp.register_blueprint(admin_bp)