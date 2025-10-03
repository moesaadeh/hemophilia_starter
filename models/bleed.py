from app import db

class Bleed(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    bleed_type = db.Column(db.String(50), nullable=False)  # joint, muscle, mucosal, other
    severity = db.Column(db.String(20), nullable=False)    # mild, moderate, severe
    location = db.Column(db.String(100))
    start_time = db.Column(db.DateTime, nullable=False)
    end_time = db.Column(db.DateTime)

    patient_id = db.Column(db.Integer, db.ForeignKey("patient.id"), nullable=False)

    def __repr__(self):
        return f"<Bleed {self.bleed_type} {self.severity}>"
