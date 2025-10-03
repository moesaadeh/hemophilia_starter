from main import db


class Patient(db.Model):
    __tablename__ = "patients"

    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    date_of_birth = db.Column(db.Date, nullable=False)
    phone_number = db.Column(db.String(15), nullable=False)
    bleeding_disorder = db.Column(db.String(50), nullable=False)

    def __repr__(self):
        return f"<Patient {self.first_name} {self.last_name}>"
