from flask import Blueprint,  jsonify
from models.project import Project


projects_bp = Blueprint("projects", __name__, url_prefix="/api/projects")

@projects_bp.route("", methods=["GET"])
def get_projects():
    projects = Project.query.order_by(Project.date.desc()).all()

    return jsonify([
        {
            "id": p.id,
            "title": p.title,
            "git": p.git,
            "contributors": p.contributors,
            "date": p.date.isoformat()
        }
        for p in projects
    ])
