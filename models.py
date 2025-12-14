from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from enum import Enum
db = SQLAlchemy()

class PositionEnum(Enum):
    member = "member"
    lead = "lead"
    co_lead = "co_lead"


class EventTagEnum(Enum):
    hackathon = "hackathon"
    ctf = "ctf"
    workshop = "workshop"



class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    hashed_password = db.Column(db.String(200), nullable=False)
    whitelisted = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return f"<User {self.email}>"
    
class News(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    date = db.Column(db.DateTime, default=datetime.utcnow)
    source = db.Column(db.String(200))
    content = db.Column(db.Text)

    def __repr__(self):
        return f"<News {self.title}>"

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    date = db.Column(db.DateTime, default=datetime.utcnow)
    git = db.Column(db.String(300))
    contributors = db.Column(db.Text)

    def __repr__(self):
        return f"<Project {self.title}>"

class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    date = db.Column(db.DateTime, nullable=False)
    tag = db.Column(db.Enum(EventTagEnum), nullable=False)

    def __repr__(self):
        return f"<Event {self.title} ({self.tag.value})>"
    

class Member(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    department = db.Column(db.String(100))
    position = db.Column(db.Enum(PositionEnum), nullable=False)
    git = db.Column(db.String(300))
    instagram = db.Column(db.String(300))
    linkedin = db.Column(db.String(300))

    def __repr__(self):
        return f"<Member {self.name} - {self.position.value}>"
    

