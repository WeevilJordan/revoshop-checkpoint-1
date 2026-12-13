from flask import Blueprint, jsonify, request
from werkzeug.security import generate_password_hash
from models import User, db

api_bp = Blueprint("api", __name__)

PRODUCTS = [
    {"id": 1, "name": "Wireless Mouse", "price": 24.99},
    {"id": 2, "name": "Mechanical Keyboard", "price": 89.50},
    {"id": 3, "name": '27" Monitor', "price": 229.99},
    {"id": 4, "name": "Notebook (A5)", "price": 4.75},
    {"id": 5, "name": "Gel Pen Pack (10)", "price": 7.20},
    {"id": 6, "name": "Desk Lamp", "price": 32.40},
    {"id": 7, "name": "Ergonomic Chair", "price": 189.00},
    {"id": 8, "name": "Water Bottle", "price": 14.95},
]


@api_bp.get("/")
def index():
    return jsonify({"status": "ok", "service": "revoshop-flask-sqlalchemy"})


@api_bp.get("/products")
def get_products():
    return jsonify(PRODUCTS), 200


@api_bp.get("/products/<int:product_id>")
def get_product(product_id):
    product = next((item for item in PRODUCTS if item["id"] == product_id), None)
    if not product:
        return jsonify({"error": "Product not found"}), 404
    return jsonify(product), 200


@api_bp.post("/users")
@api_bp.post("/register")
def register_user():
    data = request.get_json(silent=True) or {}
    username = (data.get("username") or "").strip()
    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or data.get("password_hash") or ""
    role = (data.get("role") or "customer").strip()

    if not username or not email or not password:
        return (
            jsonify({"error": "username, email, and password are required"}),
            400,
        )

    if User.query.filter_by(email=email).first():
        return jsonify({"error": "Email already registered"}), 409

    user = User(
        username=username,
        email=email,
        password_hash=generate_password_hash(password, method="pbkdf2:sha256"),
        role=role,
    )
    db.session.add(user)
    db.session.commit()

    return (
        jsonify(
            {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "role": user.role,
                "created_at": user.created_at.isoformat() if user.created_at else None,
            }
        ),
        201,
    )


@api_bp.get("/users/<int:user_id>")
def get_user(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404

    return (
        jsonify(
            {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "role": user.role,
                "created_at": user.created_at.isoformat() if user.created_at else None,
            }
        ),
        200,
    )
