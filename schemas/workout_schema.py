from marshmallow import Schema, fields, validate
from schemas.workout_exercise_schema import WorkoutExerciseSchema

class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)
    title = fields.Str(required=True, validate=validate.Length(min=3, max=100))
    date = fields.Date(required=True)
    notes = fields.Str(validate=validate.Length(max=1000))
    
    # Serializes nested workout exercises
    workout_exercises = fields.Nested(WorkoutExerciseSchema, many=True, dump_only=True)

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)
