from app import db

class Lab(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    test_name = db.Column(db.String(100), nullable=False)
    result_value = db.Column(db.Float, nullable=False)
    unit = db.Column(db.String(20))
    test_date = db.Column(db.Date, nullable=False)

    patient_id = db.Column(db.Integer, db.ForeignKey("patient.id"), nullable=False)

    def __repr__(self):
        return f"<Lab {self.test_name} {self.result_value}{self.unit if self.unit else ''}>"
