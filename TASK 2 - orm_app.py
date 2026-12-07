from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
# Settings outside code
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get("DATABASE_URL", "sqlite:///hospital.db")
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# ORM Models with Relationships
class Doctor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    specialization = db.Column(db.String(100), nullable=False)
    appointments = db.relationship('Appointment', backref='doctor', lazy=True)

class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    appointments = db.relationship('Appointment', backref='patient', lazy=True)

class Appointment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctor.id'), nullable=False)
    patient_id = db.Column(db.Integer, db.ForeignKey('patient.id'), nullable=False)
    date = db.Column(db.String(20), nullable=False)
    slot = db.Column(db.String(20), nullable=False)
    status = db.Column(db.String(20), default="Booked")

with app.app_context():
    db.create_all() # Migration - tables create

@app.route('/doctors', methods=['POST'])
def add_doctor():
    data = request.get_json()
    if not data or "name" not in data or "specialization" not in data:
        return jsonify({"error": "Missing fields"}), 400
    d = Doctor(name=data["name"], specialization=data["specialization"])
    db.session.add(d)
    db.session.commit()
    return jsonify({"id": d.id, "name": d.name}), 201

@app.route('/appointments', methods=['POST'])
def book():
    data = request.get_json()
    if not data or "doctor_id" not in data or "patient_id" not in data:
        return jsonify({"error": "Missing fields"}), 400
    # Duplicate check
    exists = Appointment.query.filter_by(doctor_id=data["doctor_id"], date=data.get("date"), slot=data.get("slot")).first()
    if exists:
        return jsonify({"error": "Slot already booked!"}), 409
    a = Appointment(doctor_id=data["doctor_id"], patient_id=data["patient_id"], date=data.get("date"), slot=data.get("slot"))
    db.session.add(a)
    db.session.commit()
    return jsonify({"id": a.id, "status": a.status}), 201

@app.route('/appointments', methods=['GET'])
def list_appointments():
    apps = Appointment.query.all()
    return jsonify([{"id": a.id, "doctor": a.doctor.name, "patient": a.patient.name, "date": a.date, "slot": a.slot} for a in apps])

if __name__ == '__main__':
    app.run(debug=False)
