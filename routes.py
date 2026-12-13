from flask import Blueprint, jsonify

from models import Category, Product, db

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    return jsonify({"status": "ok", "service": "revoshop"}), 200


@main_bp.route("/health/db")
def health_db():
    db.session.execute(db.text("SELECT 1"))
    return jsonify({"database": "connected"}), 200


@main_bp.route("/products")
def list_products():
    products = Product.query.all()
    return jsonify(
        [
            {
                "id": p.id,
                "product_name": p.product_name,
                "category_id": p.category_id,
                "category_name": p.category.name if p.category else None,
                "price": str(p.price),
                "stock": p.stock,
            }
            for p in products
        ]
    ), 200


@main_bp.route("/categories")
def list_categories():
    categories = Category.query.all()
    return jsonify(
        [
            {
                "id": c.id,
                "name": c.name,
                "description": c.description,
            }
            for c in categories
        ]
    ), 200
