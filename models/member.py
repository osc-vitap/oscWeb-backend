from models.db import db
from models.enums import PositionEnum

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
    
