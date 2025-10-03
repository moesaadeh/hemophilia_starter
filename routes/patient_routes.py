from flask import Blueprint, request, jsonify
from main import db
from models.patient import Patient
from datetime import datetime

patient_bp = Blueprint("patient_bp", __name__)

# Add a new patient
@patient_bp.route("/", methods=["POST"])
def add_patient():
    data = request.get_json()

    try:
        dob = datetime.strptime(data["date_of_birth"], "%Y-%m-%d").date()
    except ValueError:
        return jsonify({"error": "Invalid date format. Use YYYY-MM-DD."}), 400

    patient = Patient(
        first_name=data["first_name"],
        last_name=data["last_name"],
        date_of_birth=dob,
        phone_number=data["phone_number"],
        bleeding_disorder=data["bleeding_disorder"],
    )

    db.session.add(patient)
    db.session.commit()

    return jsonify({"message": "Patient added", "id": patient.id}), 201


# List all patients
@patient_bp.route("/", methods=["GET"])
def list_patients():
    patients = Patient.query.all()
    results = [
        {
            "id": p.id,
            "first_name": p.first_name,
            "last_name": p.last_name,
            "date_of_birth": p.date_of_birth.strftime("%Y-%m-%d"),
            "phone_number": p.phone_number,
            "bleeding_disorder": p.bleeding_disorder,
        }
        for p in patients
    ]
    return jsonify(results)

