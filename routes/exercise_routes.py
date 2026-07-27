from flask import Blueprint, request, jsonify
from models import db
from models.exercise import Exercise
from schemas.exercise_schema import exercise_schema, exercises_schema
from marshmallow import ValidationError

exercise_bp = Blueprint('exercise_bp', __name__)

@exercise_bp.route('/exercises', methods=['GET'])
def get_exercises():
    exercises = Exercise.query.all()
    return jsonify(exercises_schema.dump(exercises)), 200

@exercise_bp.route('/exercises/<int:id>', methods=['GET'])
def get_exercise(id):
    exercise = Exercise.query.get_or_404(id, description="Exercise not found")
    return jsonify(exercise_schema.dump(exercise)), 200

@exercise_bp.route('/exercises', methods=['POST'])
def create_exercise():
    json_data = request.get_json() or {}
    try:
        data = exercise_schema.load(json_data)
        new_exercise = Exercise(**data)
        db.session.add(new_exercise)
        db.session.commit()
        return jsonify(exercise_schema.dump(new_exercise)), 201
    except ValidationError as err:
        return jsonify({"errors": err.messages}), 400
    except ValueError as val_err:
        db.session.rollback()
        return jsonify({"error": str(val_err)}), 400

@exercise_bp.route('/exercises/<int:id>', methods=['DELETE'])
def delete_exercise(id):
    exercise = Exercise.query.get_or_404(id, description="Exercise not found")
    db.session.delete(exercise)
    db.session.commit()
    return jsonify({"message": f"Exercise {id} successfully deleted"}), 200
