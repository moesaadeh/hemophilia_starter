from flask import Blueprint, request, jsonify
from app import db
from models.infusion import Infusion
from datetime import datetime

infusion_bp = Blueprint("infusion_bp", __name__)

@infusion_bp.route("/", methods=["POST"])
def add_infusion():
    data = request.get_json(force=True)
    try:
        infusion = Infusion(
            product_name=data["product_name"],
            dose_units=int(data["dose_units"]),
            infusion_time=datetime.strptime(data["infusion_time"], "%Y-%m-%d %H:%M"),
            patient_id=int(data["patient_id"])
        )
    except KeyError as e:
        return jsonify({"error": f"Missing field: {e}"}), 400
    except ValueError:
        return jsonify({"error": "dose_units must be int; infusion_time format YYYY-MM-DD HH:MM"}), 400

    db.session.add(infusion)
    db.session.commit()
    return jsonify({"message": "Infusion added", "id": infusion.id}), 201

@infusion_bp.route("/", methods=["GET"])
def list_infusions():
    infusions = Infusion.query.all()
    return jsonify([{
        "id": i.id,
        "product_name": i.product_name,
        "dose_units": i.dose_units,
        "infusion_time": i.infusion_time.isoformat(),
        "patient_id": i.patient_id
    } for i in infusions])
