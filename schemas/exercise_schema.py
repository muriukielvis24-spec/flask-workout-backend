from marshmallow import Schema, fields, validate

class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=2, max=100))
    category = fields.Str(
        required=True, 
        validate=validate.OneOf(['Cardio', 'Strength', 'Flexibility', 'Balance'])
    )
    description = fields.Str(validate=validate.Length(max=500))

exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)
