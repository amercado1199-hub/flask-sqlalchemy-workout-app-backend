from flask import Flask, jsonify, request, make_response
from flask_migrate import Migrate
from datetime import datetime

from models import db, Workout, Exercise, WorkoutExercise

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

migrate = Migrate(app, db)


@app.route("/")
def home():
    return {"message": "Workout API Running"}


# ---------------- WORKOUT ROUTES ---------------- #

@app.route("/workouts", methods=["GET"])
def get_workouts():
    workouts = Workout.query.all()

    workout_list = []

    for workout in workouts:
        workout_list.append({
            "id": workout.id,
            "date": workout.date.strftime("%Y-%m-%d"),
            "duration_minutes": workout.duration_minutes,
            "notes": workout.notes
        })

    return jsonify(workout_list)


@app.route("/workouts/<int:id>", methods=["GET"])
def get_workout(id):
    workout = Workout.query.get(id)

    if not workout:
        return {"error": "Workout not found"}, 404

    exercises = []

    for we in workout.workout_exercises:
        exercises.append({
            "exercise_id": we.exercise.id,
            "name": we.exercise.name,
            "category": we.exercise.category,
            "reps": we.reps,
            "sets": we.sets,
            "duration_seconds": we.duration_seconds
        })

    return jsonify({
        "id": workout.id,
        "date": workout.date.strftime("%Y-%m-%d"),
        "duration_minutes": workout.duration_minutes,
        "notes": workout.notes,
        "exercises": exercises
    })


@app.route("/workouts", methods=["POST"])
def create_workout():
    data = request.get_json()

    try:
        workout = Workout(
            date=datetime.strptime(
                data["date"],
                "%Y-%m-%d"
            ).date(),
            duration_minutes=data["duration_minutes"],
            notes=data.get("notes")
        )

        db.session.add(workout)
        db.session.commit()

        return jsonify({
            "id": workout.id,
            "message": "Workout created"
        }), 201

    except Exception as e:
        return {"error": str(e)}, 400


@app.route("/workouts/<int:id>", methods=["DELETE"])
def delete_workout(id):
    workout = Workout.query.get(id)

    if not workout:
        return {"error": "Workout not found"}, 404

    db.session.delete(workout)
    db.session.commit()

    return {"message": "Workout deleted"}, 200


# ---------------- EXERCISE ROUTES ---------------- #

@app.route("/exercises", methods=["GET"])
def get_exercises():
    exercises = Exercise.query.all()

    exercise_list = []

    for exercise in exercises:
        exercise_list.append({
            "id": exercise.id,
            "name": exercise.name,
            "category": exercise.category,
            "equipment_needed": exercise.equipment_needed
        })

    return jsonify(exercise_list)


@app.route("/exercises/<int:id>", methods=["GET"])
def get_exercise(id):
    exercise = Exercise.query.get(id)

    if not exercise:
        return {"error": "Exercise not found"}, 404

    workouts = []

    for workout in exercise.workouts:
        workouts.append({
            "id": workout.id,
            "date": workout.date.strftime("%Y-%m-%d")
        })

    return jsonify({
        "id": exercise.id,
        "name": exercise.name,
        "category": exercise.category,
        "equipment_needed": exercise.equipment_needed,
        "workouts": workouts
    })


@app.route("/exercises", methods=["POST"])
def create_exercise():
    data = request.get_json()

    try:
        exercise = Exercise(
            name=data["name"],
            category=data["category"],
            equipment_needed=data.get(
                "equipment_needed",
                False
            )
        )

        db.session.add(exercise)
        db.session.commit()

        return jsonify({
            "id": exercise.id,
            "message": "Exercise created"
        }), 201

    except Exception as e:
        return {"error": str(e)}, 400


@app.route("/exercises/<int:id>", methods=["DELETE"])
def delete_exercise(id):
    exercise = Exercise.query.get(id)

    if not exercise:
        return {"error": "Exercise not found"}, 404

    db.session.delete(exercise)
    db.session.commit()

    return {"message": "Exercise deleted"}, 200


# -------- ADD EXERCISE TO WORKOUT -------- #

@app.route(
    "/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises",
    methods=["POST"]
)
def add_exercise_to_workout(workout_id, exercise_id):

    workout = Workout.query.get(workout_id)
    exercise = Exercise.query.get(exercise_id)

    if not workout or not exercise:
        return {"error": "Workout or Exercise not found"}, 404

    data = request.get_json()

    try:
        workout_exercise = WorkoutExercise(
            workout_id=workout_id,
            exercise_id=exercise_id,
            reps=data.get("reps"),
            sets=data.get("sets"),
            duration_seconds=data.get("duration_seconds")
        )

        db.session.add(workout_exercise)
        db.session.commit()

        return {
            "message": "Exercise added to workout"
        }, 201

    except Exception as e:
        return {"error": str(e)}, 400


if __name__ == "__main__":
    app.run(port=5555, debug=True)