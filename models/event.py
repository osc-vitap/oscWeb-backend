from models.db import db
from models.enums import EventTagEnum




class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    date = db.Column(db.DateTime, nullable=False)
    tag = db.Column(db.Enum(EventTagEnum), nullable=False)

    def __repr__(self):
        return f"<Event {self.title} ({self.tag.value})>"