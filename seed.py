from datetime import date
from app import create_app
from models import db
from models.workout import Workout
from models.exercise import Exercise
from models.workout_exercise import WorkoutExercise

app = create_app()

with app.app_context():
    print("Clearing database...")
    db.drop_all()
    db.create_all()

    print("Seeding exercises...")
    ex1 = Exercise(name="Bench Press", category="Strength", description="Barbell chest press on a flat bench.")
    ex2 = Exercise(name="Treadmill Run", category="Cardio", description="Moderate-pace aerobic run.")
    ex3 = Exercise(name="Bodyweight Squats", category="Strength", description="Deep squats using body mass.")

    db.session.add_all([ex1, ex2, ex3])
    db.session.commit()

    print("Seeding workouts...")
    w1 = Workout(title="Upper Body Power", date=date(2026, 3, 15), notes="Focus on slow eccentric motion.")
    w2 = Workout(title="Morning Cardio", date=date(2026, 3, 16), notes="Keep HR under 150 bpm.")

    db.session.add_all([w1, w2])
    db.session.commit()

    print("Linking exercises to workouts...")
    we1 = WorkoutExercise(workout_id=w1.id, exercise_id=ex1.id, sets=4, reps=10)
    we2 = WorkoutExercise(workout_id=w1.id, exercise_id=ex3.id, sets=3, reps=15)
    we3 = WorkoutExercise(workout_id=w2.id, exercise_id=ex2.id, sets=1, duration_minutes=30)

    db.session.add_all([we1, we2, we3])
    db.session.commit()

    print("Database successfully seeded!")
