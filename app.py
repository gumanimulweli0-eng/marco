from flask import Flask, request, jsonify

app = Flask(__name__)

# Temporary storage
appointments = []

@app.route("/appointments", methods=["POST"])
def create_appointment():
    data = request.json
    appointment = {
        "id": len(appointments) + 1,
        "patient": data.get("patient"),
        "doctor": data.get("doctor"),
        "date": data.get("date"),
        "time": data.get("time")
    }
    appointments.append(appointment)
    return jsonify({"message": "Appointment booked", "appointment": appointment}), 201

@app.route("/appointments", methods=["GET"])
def list_appointments():
    return jsonify(appointments)

if __name__ == "__main__":
    app.run(debug=True)