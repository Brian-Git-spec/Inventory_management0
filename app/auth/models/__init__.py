from app.auth.models.user import User
from app.auth.models.role import Role
from app.auth.models.client import Client
from app.products.models.product import Product

# Exports them for easy access
__all__ = ['User', 'Role', 'Client', 'Product']