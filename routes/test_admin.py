from flask import Blueprint, jsonify
from middlewares.auth import auth_required
from middlewares.admin import admin_required

test_bp = Blueprint("test", __name__)

@test_bp.route("/admin-test", methods=["GET"])
@auth_required
@admin_required
def admin_test():
    return jsonify({"message": "Admin access confirmed"})
