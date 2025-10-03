from flask import Blueprint, request, jsonify
from app import db
from models.lab import Lab
from datetime import datetime

lab_bp = Blueprint("lab_bp", __name__)

@lab_bp.route("/", methods=["POST"])
def add_lab():
    data = request.get_json(force=True)
    try:
        lab = Lab(
            test_name=data["test_name"],
            result_value=float(data["result_value"]),
            unit=data.get("unit"),
            test_date=datetime.strptime(data["test_date"], "%Y-%m-%d").date(),
            patient_id=int(data["patient_id"])
        )
    except KeyError as e:
        return jsonify({"error": f"Missing field: {e}"}), 400
    except ValueError:
        return jsonify({"error": "result_value must be number; test_date must be YYYY-MM-DD"}), 400

    db.session.add(lab)
    db.session.commit()
    return jsonify({"message": "Lab added", "id": lab.id}), 201

@lab_bp.route("/", methods=["GET"])
def list_labs():
    labs = Lab.query.all()
    return jsonify([{
        "id": l.id,
        "test_name": l.test_name,
        "result_value": l.result_value,
        "unit": l.unit,
        "test_date": l.test_date.isoformat(),
        "patient_id": l.patient_id
    } for l in labs])
