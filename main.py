from flask import Flask, request, jsonify

app = Flask(__name__)

# Example in-memory storage
students = []

@app.route("/")
def home():
    return "Smart Attendance Backend is running!"

@app.route("/add-student", methods=["POST"])
def add_student():
    data = request.get_json()
    students.append(data)
    return jsonify({"message": "Student added", "data": data}), 201

@app.route("/get-students", methods=["GET"])
def get_students():
    return jsonify(students), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
