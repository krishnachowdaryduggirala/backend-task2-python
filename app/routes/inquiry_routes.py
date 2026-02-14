from flask import Blueprint, request, jsonify
from app import db
from app.models.inquiry import Inquiry
from flask_jwt_extended import jwt_required

inquiry_bp = Blueprint('inquiry', __name__)

@inquiry_bp.route('/', methods=['POST'])
def create_inquiry():
    data = request.get_json()
    inquiry = Inquiry(**data)
    db.session.add(inquiry)
    db.session.commit()
    return jsonify({"message": "Inquiry submitted"}), 201

@inquiry_bp.route('/', methods=['GET'])
@jwt_required()
def get_inquiries():
    inquiries = Inquiry.query.all()
    return jsonify([{
        "id": i.id,
        "name": i.name,
        "email": i.email,
        "service": i.service,
        "requirements": i.requirements,
        "status": i.status
    } for i in inquiries])

@inquiry_bp.route('/<int:id>', methods=['PUT'])
@jwt_required()
def update_status(id):
    inquiry = Inquiry.query.get_or_404(id)
    inquiry.status = request.json.get("status")
    db.session.commit()
    return jsonify({"message": "Status updated"})

@inquiry_bp.route('/<int:id>', methods=['DELETE'])
@jwt_required()
def delete_inquiry(id):
    inquiry = Inquiry.query.get_or_404(id)
    db.session.delete(inquiry)
    db.session.commit()
    return jsonify({"message": "Inquiry deleted"})