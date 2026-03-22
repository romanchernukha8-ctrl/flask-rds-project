from flask import Blueprint, jsonify
from app.db import get_db
from app.auth import token_required

bp = Blueprint("routes", __name__)

# Get all products
@bp.route("/products")
@token_required
def get_products():
    conn = get_db()

    with conn.cursor() as cursor:
        cursor.execute("SELECT * FROM products")
        result = cursor.fetchall()

    conn.close()
    return jsonify(result)

# Debug database connection
@bp.route("/debug-db")
@token_required
def debug_db():
    conn = get_db()

    with conn.cursor() as cursor:
        # Get current database name
        cursor.execute("SELECT current_database()")
        db = cursor.fetchone()

        # Get list of tables in public schema
        cursor.execute("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema='public'
        """)
        tables = cursor.fetchall()

    conn.close()

    return {
        "database": db,
        "tables": tables
    }


# Health check endpoint (used by monitoring systems)
@bp.route("/health")
def health():
    return {"status": "ok"}
