from flask import Blueprint, request, jsonify
from models.db import db
from models.member import Member
from models.enums import PositionEnum
from middlewares.auth import auth_required
from middlewares.admin import admin_required

admin_members_bp = Blueprint(
    "admin_members",
    __name__,
    url_prefix="/api/admin/members"
)

# CREATE member
@admin_members_bp.route("", methods=["POST"])
@auth_required
@admin_required
def create_member():
    data = request.json

    position = data["position"].lower()

    if position not in [p.value for p in PositionEnum]:
        return jsonify({
            "error": "Invalid position",
            "allowed": [p.value for p in PositionEnum]
        }), 400

    member = Member(
        name=data["name"],
        department=data["department"],
        position=position,
        git=data.get("git"),
        linkedin=data.get("linkedin"),
        instagram=data.get("instagram")
    )

    db.session.add(member)
    db.session.commit()

    return jsonify({"message": "Member created", "id": member.id}), 201


# UPDATE member
@admin_members_bp.route("/<int:member_id>", methods=["PUT"])
@auth_required
@admin_required
def update_member(member_id):
    member = Member.query.get_or_404(member_id)
    data = request.json

    if "position" in data:
        pos = data["position"].lower()
        if pos not in [p.value for p in PositionEnum]:
            return jsonify({
                "error": "Invalid position",
                "allowed": [p.value for p in PositionEnum]
            }), 400
        member.position = pos

    member.name = data.get("name", member.name)
    member.department = data.get("department", member.department)
    member.git = data.get("git", member.git)
    member.linkedin = data.get("linkedin", member.linkedin)
    member.instagram = data.get("instagram", member.instagram)

    db.session.commit()
    return jsonify({"message": "Member updated"})


# DELETE member
@admin_members_bp.route("/<int:member_id>", methods=["DELETE"])
@auth_required
@admin_required
def delete_member(member_id):
    member = Member.query.get_or_404(member_id)

    db.session.delete(member)
    db.session.commit()

    return jsonify({"message": "Member deleted"})
