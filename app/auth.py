import os
from functools import wraps
from flask import request, jsonify

API_TOKEN = os.getenv("API_TOKEN")

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):

        auth_header = request.headers.get("Authorization")

        if not auth_header:
            return jsonify({"message": "Token is missing"}), 401

        if not auth_header.startswith("Bearer "):
            return jsonify({"message": "Invalid token format"}), 401

        token = auth_header.split(" ")[1]

        if token != API_TOKEN:
            return jsonify({"message": "Invalid token"}), 401

        return f(*args, **kwargs)

    return decorated
