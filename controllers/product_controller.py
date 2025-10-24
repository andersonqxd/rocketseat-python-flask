from flask import jsonify, request
from config.database import db
from models.product_model import Product

def add_product():
    data = request.json
    if "name" not in data or "price" not in data:
        return jsonify({"error": "Invalid product data"}), 400

    new_product = Product(
        name=data["name"],
        price=data["price"],
        description=data.get("description", "")
    )
    db.session.add(new_product)
    db.session.commit()

    return jsonify({"message": "Product added successfully"}), 201


def delete_product(product_id):
    product = Product.query.get(product_id)
    if product:
        db.session.delete(product)
        db.session.commit()
        return jsonify({"message": "Product deleted successfully"}), 200
    
    return jsonify({"message": "Product not found"}), 404
