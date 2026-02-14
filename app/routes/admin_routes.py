from flask import Blueprint, request, jsonify
from app import db
from app.models.admin import Admin
from flask_jwt_extended import create_access_token

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    admin = Admin(email=data['email'])
    admin.set_password(data['password'])
    db.session.add(admin)
    db.session.commit()
    return jsonify({"message": "Admin registered"}), 201

@admin_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    admin = Admin.query.filter_by(email=data['email']).first()
    if not admin or not admin.check_password(data['password']):
        return jsonify({"message": "Invalid credentials"}), 401

    token = create_access_token(identity=admin.id)
    return jsonify({"access_token": token})