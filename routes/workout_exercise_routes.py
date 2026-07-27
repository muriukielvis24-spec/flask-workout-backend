from flask import Blueprint, request, jsonify
from models import db
from models.workout import Workout
from models.exercise import Exercise
from models.workout_exercise import WorkoutExercise
from schemas.workout_exercise_schema import workout_exercise_schema
from marshmallow import ValidationError

workout_exercise_bp = Blueprint('workout_exercise_bp', __name__)

@workout_exercise_bp.route('/workouts/<int:workout_id>/exercises', methods=['POST'])
def add_exercise_to_workout(workout_id):
    Workout.query.get_or_404(workout_id, description="Workout not found")
    
    json_data = request.get_json() or {}
    json_data['workout_id'] = workout_id

    try:
        data = workout_exercise_schema.load(json_data)
        
        # Verify target exercise exists
        Exercise.query.get_or_404(data['exercise_id'], description="Exercise not found")

        assignment = WorkoutExercise(**data)
        db.session.add(assignment)
        db.session.commit()
        return jsonify(workout_exercise_schema.dump(assignment)), 201
    except ValidationError as err:
        return jsonify({"errors": err.messages}), 400
    except ValueError as val_err:
        db.session.rollback()
        return jsonify({"error": str(val_err)}), 400
