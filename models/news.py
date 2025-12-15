from models.db import db
from datetime import datetime


class News(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    date = db.Column(db.DateTime, default=datetime.utcnow)
    source = db.Column(db.String(200))
    content = db.Column(db.Text)

    def __repr__(self):
        return f"<News {self.title}>"