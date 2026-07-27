# Workout Application Backend API

A RESTful backend API for personal trainers to track client workouts, manage reusable exercises, and assign exercises with specific set, rep, and duration parameters to workouts.

## Tech Stack
* Python 3.8+
* Flask
* Flask-SQLAlchemy
* Flask-Migrate
* Marshmallow

## Installation & Setup

1. **Clone or Extract the repository:**
   ```bash
   cd workout-backend
   ```

2. **Install dependencies with Pipenv:**
   ```bash
   pipenv install
   pipenv shell
   ```

3. **Initialize and Seed Database:**
   ```bash
   python seed.py
   ```

## Running the Application

Execute the following command to start the development server:
```bash
python app.py
```
The API will run at `http://127.0.0.1:5555`.

---

## API Endpoints

### Workouts
* `GET /workouts` - Fetch all workouts (includes nested exercises).
* `GET /workouts/<id>` - Fetch a single workout by ID.
* `POST /workouts` - Create a new workout.
  * **Payload:** `{"title": "Full Body Day", "date": "2026-03-20", "notes": "Felt great"}`
* `DELETE /workouts/<id>` - Remove a workout.

### Exercises
* `GET /exercises` - Fetch all available exercises.
* `GET /exercises/<id>` - Fetch a single exercise by ID.
* `POST /exercises` - Create a new exercise.
  * **Payload:** `{"name": "Deadlift", "category": "Strength", "description": "Barbell conventional deadlift"}`
* `DELETE /exercises/<id>` - Remove an exercise.

### Workout Exercises (Join Endpoint)
* `POST /workouts/<workout_id>/exercises` - Add an exercise to a workout.
  * **Payload:** `{"exercise_id": 1, "sets": 4, "reps": 12, "duration_minutes": null}`
