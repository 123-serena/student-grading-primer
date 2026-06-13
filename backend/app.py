from flask import Flask, jsonify, request
from flask_cors import CORS

import db

app = Flask(__name__)
CORS(app)

# Instructions:
# - Use the functions in backend/db.py in your implementation.
# - You are free to use additional data structures in your solution
# - You must define and tell your tutor one edge case you have devised and how you have addressed this

@app.route("/students")
def get_students():
    """
    Route to fetch all students from the database
    return: Array of student objects
    """
    return jsonify(db.get_all_students()), 200


@app.route("/students", methods=["POST"])
def create_student():
    """
    Route to create a new student
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The created student if successful
    """
    student_data = request.json
    if not student_data or not str(student_data.get('name', '')).strip() or not str(student_data.get('course', '')).strip():
        return jsonify({'error': 'name and course are required'}), 404
    mark = student_data.get('mark', 0)
    if not isinstance(mark, int) or mark < 0 or mark > 100:
        return jsonify({'error': 'mark must be an integer between 0 and 100'}), 404
    student = db.insert_student(student_data['name'].strip(), student_data['course'].strip(), mark)
    return jsonify(student), 200


@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    """
    Route to update student details by id
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The updated student if successful
    """
    student_data = request.json
    if not student_data:
        return jsonify({'error': 'Request body required'}), 404
    mark = student_data.get('mark')
    if mark is not None and (not isinstance(mark, int) or mark < 0 or mark > 100):
        return jsonify({'error': 'mark must be an integer between 0 and 100'}), 404
    student = db.update_student(student_id, student_data.get('name'), student_data.get('course'), mark)
    if student is None:
        return jsonify({'error': 'Student not found'}), 404
    return jsonify(student), 200


@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    """
    Route to delete student by id
    return: The deleted student
    """
    student = db.delete_student(student_id)
    if student is None:
        return jsonify({'error': 'Student not found'}), 404
    return jsonify(student), 200


@app.route("/stats")
def get_stats():
    """
    Route to show the stats of all student marks 
    return: An object with the stats (count, average, min, max)
    """
    students = db.get_all_students()
    if not students:
        return jsonify({'count': 0, 'average': None, 'min': None, 'max': None}), 200
    marks = [s['mark'] for s in students]
    return jsonify({
        'count': len(marks),
        'average': sum(marks) / len(marks),
        'min': min(marks),
        'max': max(marks),
    }), 200


@app.route("/")
def health():
    """Health check."""
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
