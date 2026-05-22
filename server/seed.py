#!/usr/bin/env python3

from datetime import date

from app import app
from models import db, Workout, Exercise, WorkoutExercise

with app.app_context():

    print("Deleting old data...")

    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    print("Creating exercises...")

    e1 = Exercise(
        name="Bench Press",
        category="Chest",
        equipment_needed=True
    )

    e2 = Exercise(
        name="Push Ups",
        category="Bodyweight",
        equipment_needed=False
    )

    e3 = Exercise(
        name="Squats",
        category="Legs",
        equipment_needed=False
    )

    print("Creating workouts...")

    w1 = Workout(
        date=date(2026, 5, 1),
        duration_minutes=60,
        notes="Upper body workout"
    )

    w2 = Workout(
        date=date(2026, 5, 2),
        duration_minutes=45,
        notes="Leg day"
    )

    db.session.add_all([
        e1, e2, e3,
        w1, w2
    ])

    db.session.commit()

    print("Creating workout exercises...")

    we1 = WorkoutExercise(
        workout_id=w1.id,
        exercise_id=e1.id,
        reps=10,
        sets=4,
        duration_seconds=0
    )

    we2 = WorkoutExercise(
        workout_id=w1.id,
        exercise_id=e2.id,
        reps=20,
        sets=3,
        duration_seconds=0
    )

    we3 = WorkoutExercise(
        workout_id=w2.id,
        exercise_id=e3.id,
        reps=15,
        sets=5,
        duration_seconds=0
    )

    db.session.add_all([
        we1,
        we2,
        we3
    ])

    db.session.commit()

    print("Database seeded!")