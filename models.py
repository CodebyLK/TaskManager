from app import db
from datetime import datetime, timezone

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    date = db.Column(db.DateTime, default=lambda:datetime.now(timezone))

    def __repr__(self):
        return f"Task('{self.title} created on '{self.date.strftime('%Y-%m-%d %H:%M:%S')}')"