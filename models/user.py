from extensions import db  # ✅ FIXED — no circular import
from flask_login import UserMixin

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    diet_type = db.Column(db.String(50))
    allergies = db.Column(db.String(255))
    preferences = db.Column(db.String(255))

    def __repr__(self):
        return f'<User {self.username}>'
