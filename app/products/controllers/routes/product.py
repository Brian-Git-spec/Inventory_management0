from flask import Blueprint,request
from flask_login import login_required
from app.products.services.product_service import ProductService
from  app.auth.utils.responses import ApiResponse
from app.auth.utils.middleware.decorators import role_required

admin_bp = Blueprint('product_auth', __name__)

@admin_bp.route('/products', methods=['POST'])
@login_required
@role_required('admin')
def add_product():
    data = request.get_json()
    result, status_code  = ProductService.create_product(data)

    if result["success"]:
        return ApiResponse(
            status="success", 
            message="Product added!", 
            data=result, 
            code=status_code
        ).to_json()

    if result["success"]:
        return ApiResponse("success", "Product added!").to_json()
    return ApiResponse("error", result["message"], code=400).to_json()
