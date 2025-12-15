from models.db import db
from datetime import datetime

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    date = db.Column(db.DateTime, default=datetime.utcnow)
    git = db.Column(db.String(300))
    contributors = db.Column(db.Text)

    def __repr__(self):
        return f"<Project {self.title}>"