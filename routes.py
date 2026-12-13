from flask import Blueprint, jsonify

from models import Category, Order, OrderItem, Product, User, db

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


@main_bp.route("/users")
def list_users():
    users = User.query.all()
    return jsonify(
        [
            {
                "id": u.id,
                "name": getattr(u, "name", None) or getattr(u, "full_name", None),
                "email": getattr(u, "email", None),
            }
            for u in users
        ]
    ), 200


@main_bp.route("/orders")
def list_orders():
    orders = Order.query.all()
    return jsonify(
        [
            {
                "id": o.id,
                "user_id": o.user_id,
                "status": o.status,
                "total_price": str(o.total_price),
                "ordered_at": o.ordered_at.isoformat() if o.ordered_at else None,
            }
            for o in orders
        ]
    ), 200


@main_bp.route("/order-items")
def list_order_items():
    items = OrderItem.query.all()
    return jsonify(
        [
            {
                "id": item.id,
                "order_id": item.order_id,
                "product_id": item.product_id,
                "product_name": item.product.product_name if getattr(item, "product", None) else None,
                "quantity": item.quantity,
                "unit_price": str(item.unit_price),
            }
            for item in items
        ]
    ), 200
