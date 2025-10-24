from flask import Blueprint
from controllers.product_controller import add_product, delete_product

product_bp = Blueprint("product_bp", __name__)

product_bp.route("/api/products/add", methods=["POST"])(add_product)
product_bp.route("/api/products/delete/<int:product_id>", methods=["DELETE"])(delete_product)
