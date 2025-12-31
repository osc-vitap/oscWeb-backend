from functools import wraps
from flask import jsonify, g

def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        user = getattr(g, "user", None)

        if not user:
            return jsonify({"error": "Unauthorized"}), 401

        if not user.whitelisted:
            return jsonify({"error": "Admin access required"}), 403

        return f(*args, **kwargs)

    return decorated
