from app import db

class Inquiry(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    service = db.Column(db.String(100), nullable=False)
    requirements = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(50), default="Pending")