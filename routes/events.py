from flask import Blueprint, request, jsonify
from models.db import db
from models.event import Event
from datetime import datetime

events_bp = Blueprint("events", __name__, url_prefix="/api/events")

#for frontend

@events_bp.route("", methods=["GET"])
def get_events():
    events = Event.query.order_by(Event.date.desc()).all()

    return jsonify([
        {
            "id": e.id,
            "title": e.title,
            "date": e.date.isoformat(),
            "tag": e.tag.value
        }
        for e in events
    ])

#post for create admin

@events_bp.route("", methods=["POST"])
def create_event():
    data = request.get_json()

    event = Event(
        title=data["title"],
        date=datetime.fromisoformat(data["date"]),
        tag=data["tag"]
    )

    db.session.add(event)
    db.session.commit()

    return {"message": "Event created"}, 201