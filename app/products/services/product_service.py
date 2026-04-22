from app.products.models.repo.product_repo import ProductRepository

class ProductService:
    @staticmethod
    def list_products():
        products = ProductRepository.get_all()
        return [
            {"id": p.id, "name": p.name, "price": p.price, "stock": p.stock} 
            for p in products
        ]

    @staticmethod
    def create_product(data):
        if not data.get('name') or not data.get('price'):
            return {"success": False, "message": "Name and Price are required"}, 400
        
        product = ProductRepository.create(data)
        return {"success": True, "product_id": product.id}, 201

    @staticmethod
    def delete_product(product_id):
        product = ProductRepository.get_by_id(product_id)
        if not product:
            return {"success": False, "message": "Product not found"}, 404
        
        ProductRepository.delete(product)
        return {"success": True, "message": "Product deleted"}, 200