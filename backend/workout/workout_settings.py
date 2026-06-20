import sys

def get_workout_settings(exercise_name):
    if len(sys.argv) >= 3:
        target_reps = int(sys.argv[1])
        target_time = int(sys.argv[2])
        return target_reps, target_time

    return 10, 60