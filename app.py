from flask import Flask
from flask_migrate import Migrate
from models import db
from routes.workout_routes import workout_bp
from routes.exercise_routes import exercise_bp
from routes.workout_exercise_routes import workout_exercise_bp

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///workout_app.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    Migrate(app, db)

    # Register blueprints
    app.register_blueprint(workout_bp)
    app.register_blueprint(exercise_bp)
    app.register_blueprint(workout_exercise_bp)

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(port=5555, debug=True)
