from flask import Blueprint, request, jsonify
from models.db import db
from models.project import Project
from middlewares.auth import auth_required
from middlewares.admin import admin_required
from datetime import datetime

admin_projects_bp = Blueprint(
    "admin_projects",
    __name__,
    url_prefix="/api/admin/projects"
)

# CREATE project
@admin_projects_bp.route("", methods=["POST"])
@auth_required
@admin_required
def create_project():
    data = request.json

    project = Project(
        title=data["title"],
        git=data["git"],
        contributors=data["contributors"],
        date=datetime.fromisoformat(data["date"])
    )

    db.session.add(project)
    db.session.commit()

    return jsonify({"message": "Project created", "id": project.id}), 201


# UPDATE project
@admin_projects_bp.route("/<int:project_id>", methods=["PUT"])
@auth_required
@admin_required
def update_project(project_id):
    project = Project.query.get_or_404(project_id)
    data = request.json

    project.title = data.get("title", project.title)
    project.git = data.get("git", project.git)
    project.contributors = data.get("contributors", project.contributors)
    project.date = (
        datetime.fromisoformat(data["date"])
        if "date" in data else project.date
    )

    db.session.commit()
    return jsonify({"message": "Project updated"})


# DELETE project
@admin_projects_bp.route("/<int:project_id>", methods=["DELETE"])
@auth_required
@admin_required
def delete_project(project_id):
    project = Project.query.get_or_404(project_id)

    db.session.delete(project)
    db.session.commit()

    return jsonify({"message": "Project deleted"})
