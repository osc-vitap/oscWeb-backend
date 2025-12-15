from flask import Blueprint, request, jsonify
from models.db import db
from models.member import Member


members_bp= Blueprint("members",__name__,url_prefix="/api/members")

@members_bp.route("", methods=["GET"])
def get_members():
    members = Member.query.all()

    return jsonify([
        {
            "id": m.id,
            "name": m.name,
            "department": m.department,
            "position": m.position.value,
            "git": m.git,
            "linkedin": m.linkedin,
            "instagram": m.instagram
        }
        for m in members
    ])
