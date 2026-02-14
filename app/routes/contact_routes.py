from flask import Blueprint, request, jsonify
from app import db
from app.models.contact import Contact
from flask_jwt_extended import jwt_required

contact_bp = Blueprint('contact', __name__)

@contact_bp.route('/', methods=['POST'])
def create_contact():
    data = request.get_json()
    contact = Contact(**data)
    db.session.add(contact)
    db.session.commit()
    return jsonify({"message": "Contact submitted"}), 201

@contact_bp.route('/', methods=['GET'])
@jwt_required()
def get_contacts():
    contacts = Contact.query.all()
    return jsonify([{
        "id": c.id,
        "name": c.name,
        "email": c.email,
        "phone": c.phone,
        "message": c.message
    } for c in contacts])