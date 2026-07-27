from models import db
from sqlalchemy.orm import validates

class WorkoutExercise(db.Model):
    __tablename__ = 'workout_exercises'

    id = db.Column(db.Integer, primary_key=True)
    
    # Foreign Key Constraints
    workout_id = db.Column(db.Integer, db.ForeignKey('workouts.id'), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey('exercises.id'), nullable=False)
    
    # Table Constraints: CHECK constraints for sets/reps
    sets = db.Column(db.Integer, nullable=False)
    reps = db.Column(db.Integer, nullable=True)
    duration_minutes = db.Column(db.Integer, nullable=True)

    __table_args__ = (
        db.CheckConstraint('sets > 0', name='check_sets_positive'),
    )

    # Relationships
    workout = db.relationship('Workout', back_populates='workout_exercises')
    exercise = db.relationship('Exercise', back_populates='workout_exercises')

    # Model Validations
    @validates('sets')
    def validate_sets(self, key, sets):
        if sets is None or sets <= 0:
            raise ValueError("Sets must be a positive integer greater than 0.")
        return sets

    @validates('reps', 'duration_minutes')
    def validate_positive_values(self, key, val):
        if val is not None and val < 0:
            raise ValueError(f"{key.capitalize()} cannot be negative.")
        return val
