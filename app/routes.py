from flask import Blueprint, jsonify, request
from .models import Bank, Branch
from db import db
from sqlalchemy.orm import joinedload

api = Blueprint('api', __name__)

@api.route('/api/banks', methods=['GET'])
def get_banks():
    # Fetch all banks
    banks = Bank.query.all()
    return jsonify([{'id': b.id, 'name': b.name} for b in banks])

@api.route('/api/branches', methods=['GET'])
def get_branches():
    # check for bank_id parameter
    bank_id = request.args.get('bank_id')
    if not bank_id:
        return jsonify({'error': 'bank_id parameter is required'}), 400
    # Fetch branches for the given bank_id
    bank=Bank.query.options(db.joinedload(Bank.branches)).filter_by(id=bank_id).first()
    if not bank:
        return jsonify({'error': 'Bank not found'}), 404
    branches = bank.branches
    return jsonify([
        {   
            'bank_name': bank.name,
            'ifsc': br.ifsc,
            'branch': br.branch,
            'city': br.city,
            'state': br.state
        } for br in branches
    ])


@api.route('/api/branch', methods=['GET'])
def get_branch():
    # fetch single branch by IFSC
    ifsc = request.args.get('ifsc')
    if not ifsc:
        return jsonify({'error': 'ifsc parameter is required'}), 400

    branch = Branch.query.options(joinedload(Branch.bank)).filter_by(ifsc=ifsc).first()
    if not branch:
        return jsonify({'error': 'Branch not found'}), 404

    return jsonify({
        'ifsc': branch.ifsc,
        'branch': branch.branch,
        'address': branch.address,
        'city': branch.city,
        'district': branch.district,
        'state': branch.state,
        'bank': {
            'id': branch.bank.id,
            'name': branch.bank.name
        }
    })
    
@api.route("/", methods=["GET"])
def index():
    return {
        "message": "Bank API is running",
        "available_endpoints": [
            "/api/banks",
            "/api/branches?bank_id=<id>",
            "/api/branch?ifsc=<ifsc>"
        ]
    }
