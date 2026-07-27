from flask import Blueprint, request, jsonify
from models import db
from models.workout import Workout
from schemas.workout_schema import workout_schema, workouts_schema
from marshmallow import ValidationError

workout_bp = Blueprint('workout_bp', __name__)

@workout_bp.route('/workouts', methods=['GET'])
def get_workouts():
    workouts = Workout.query.all()
    return jsonify(workouts_schema.dump(workouts)), 200

@workout_bp.route('/workouts/<int:id>', methods=['GET'])
def get_workout(id):
    workout = Workout.query.get_or_404(id, description="Workout not found")
    return jsonify(workout_schema.dump(workout)), 200

@workout_bp.route('/workouts', methods=['POST'])
def create_workout():
    json_data = request.get_json() or {}
    try:
        data = workout_schema.load(json_data)
        new_workout = Workout(**data)
        db.session.add(new_workout)
        db.session.commit()
        return jsonify(workout_schema.dump(new_workout)), 201
    except ValidationError as err:
        return jsonify({"errors": err.messages}), 400
    except ValueError as val_err:
        db.session.rollback()
        return jsonify({"error": str(val_err)}), 400

@workout_bp.route('/workouts/<int:id>', methods=['DELETE'])
def delete_workout(id):
    workout = Workout.query.get_or_404(id, description="Workout not found")
    db.session.delete(workout)
    db.session.commit()
    return jsonify({"message": f"Workout {id} successfully deleted"}), 200
