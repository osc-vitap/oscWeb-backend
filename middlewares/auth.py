from functools import wraps
from flask import request, jsonify, g
from models.user import User
from models.db import db

def auth_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get("Authorization")

        if not token:
            return jsonify({"error": "Authorization token missing"}), 401

        # Expecting: Authorization: Bearer <token>
        try:
            token = token.split(" ")[1]
        except IndexError:
            return jsonify({"error": "Invalid token format"}), 401

        # TEMP SIMPLE AUTH (replace later with JWT)
        user = User.query.filter_by(username=token).first()

        if not user:
            return jsonify({"error": "Invalid token"}), 401

        g.user = user
        return f(*args, **kwargs)

    return decorated
