from flask import Blueprint, request, jsonify
from app import db
from models.bleed import Bleed
from datetime import datetime

bleed_bp = Blueprint("bleed_bp", __name__)

@bleed_bp.route("/", methods=["POST"])
def add_bleed():
    data = request.get_json(force=True)
    try:
        bleed = Bleed(
            bleed_type=data["bleed_type"],
            severity=data["severity"],
            location=data.get("location"),
            start_time=datetime.strptime(data["start_time"], "%Y-%m-%d %H:%M"),
            end_time=datetime.strptime(data["end_time"], "%Y-%m-%d %H:%M") if data.get("end_time") else None,
            patient_id=int(data["patient_id"])
        )
    except KeyError as e:
        return jsonify({"error": f"Missing field: {e}"}), 400
    except ValueError:
        return jsonify({"error": "start_time/end_time must be YYYY-MM-DD HH:MM"}), 400

    db.session.add(bleed)
    db.session.commit()
    return jsonify({"message": "Bleed added", "id": bleed.id}), 201

@bleed_bp.route("/", methods=["GET"])
def list_bleeds():
    bleeds = Bleed.query.all()
    return jsonify([{
        "id": b.id,
        "bleed_type": b.bleed_type,
        "severity": b.severity,
        "location": b.location,
        "start_time": b.start_time.isoformat(),
        "end_time": b.end_time.isoformat() if b.end_time else None,
        "patient_id": b.patient_id
    } for b in bleeds])
