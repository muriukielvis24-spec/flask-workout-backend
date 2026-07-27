from marshmallow import Schema, fields, validate
from schemas.exercise_schema import ExerciseSchema

class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    workout_id = fields.Int(required=True)
    exercise_id = fields.Int(required=True)
    sets = fields.Int(required=True, validate=validate.Range(min=1, max=100))
    reps = fields.Int(validate=validate.Range(min=1, max=500))
    duration_minutes = fields.Int(validate=validate.Range(min=1, max=1440))
    
    # Nested representation of exercise details
    exercise = fields.Nested(ExerciseSchema, dump_only=True)

workout_exercise_schema = WorkoutExerciseSchema()
workout_exercises_schema = WorkoutExerciseSchema(many=True)
