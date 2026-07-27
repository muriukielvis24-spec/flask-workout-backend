from models import db
from sqlalchemy.orm import validates
from datetime import datetime

class Workout(db.Model):
    __tablename__ = 'workouts'

    id = db.Column(db.Integer, primary_key=True)
    
    # Table Constraints: NOT NULL, UNIQUE, and CHECK constraint
    title = db.Column(db.String(100), nullable=False, unique=True)
    date = db.Column(db.Date, nullable=False, default=datetime.utcnow)
    notes = db.Column(db.Text, nullable=True)

    __table_args__ = (
        db.CheckConstraint('length(title) >= 3', name='check_title_min_length'),
    )

    # Relationships
    workout_exercises = db.relationship('WorkoutExercise', back_populates='workout', cascade='all, delete-orphan')

    # Model Validations
    @validates('title')
    def validate_title(self, key, title):
        if not title or len(title.strip()) < 3:
            raise ValueError("Workout title must be at least 3 characters long.")
        return title.strip()

    @validates('date')
    def validate_date(self, key, date_value):
        if isinstance(date_value, str):
            try:
                date_value = datetime.strptime(date_value, '%Y-%m-%d').date()
            except ValueError:
                raise ValueError("Date must be in YYYY-MM-DD format.")
        return date_value
