from app import db

class Infusion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product_name = db.Column(db.String(100), nullable=False)
    dose_units = db.Column(db.Integer, nullable=False)
    infusion_time = db.Column(db.DateTime, nullable=False)

    patient_id = db.Column(db.Integer, db.ForeignKey("patient.id"), nullable=False)

    def __repr__(self):
        return f"<Infusion {self.product_name} {self.dose_units}>"
