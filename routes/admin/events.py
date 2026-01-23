from flask import Blueprint, request, jsonify
from models.db import db
from models.event import Event
from middlewares.auth import auth_required
from middlewares.admin import admin_required
from datetime import datetime

admin_events_bp = Blueprint(
    "admin_events",
    __name__,
    url_prefix="/api/admin/events"
)

# CREATE event
@admin_events_bp.route("", methods=["POST"])
@auth_required
@admin_required
def create_event():
    data = request.json

    event = Event(
        title=data["title"],
        date=datetime.fromisoformat(data["date"]),
        tag=data["tag"]
    )

    db.session.add(event)
    db.session.commit()

    return jsonify({"message": "Event created", "id": event.id}), 201


# UPDATE event
@admin_events_bp.route("/<int:event_id>", methods=["PUT"])
@auth_required
@admin_required
def update_event(event_id):
    event = Event.query.get_or_404(event_id)
    data = request.json

    event.title = data.get("title", event.title)
    event.date = (
        datetime.fromisoformat(data["date"])
        if "date" in data else event.date
    )
    event.tag = data.get("tag", event.tag)

    db.session.commit()
    return jsonify({"message": "Event updated"})


# DELETE event
@admin_events_bp.route("/<int:event_id>", methods=["DELETE"])
@auth_required
@admin_required
def delete_event(event_id):
    event = Event.query.get_or_404(event_id)

    db.session.delete(event)
    db.session.commit()

    return jsonify({"message": "Event deleted"})
