from datetime import datetime
from app.extensions import db

class TaskAudit(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    task_id = db.Column(db.Integer, nullable=False)
    action = db.Column(db.String(100))
    actor = db.Column(db.String(80))
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
