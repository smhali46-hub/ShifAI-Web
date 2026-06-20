def squat_feedback(knee_angle, back_angle):
    if back_angle < 100:
        return "Keep your back straight"
    elif knee_angle > 130:
        return "Go lower"
    elif knee_angle < 115:
        return "Good squat"
    else:
        return "Continue"

def pushup_feedback(elbow_angle, body_angle):
    if body_angle < 145:
        return "Keep your body straight"
    elif elbow_angle > 110:
        return "Go lower"
    elif elbow_angle < 100:
        return "Good push-up"
    else:
        return "Continue"

def bicep_feedback(elbow_angle):
    if elbow_angle > 130:
        return "Curl higher"
    elif elbow_angle < 70:
        return "Good curl"
    else:
        return "Control the movement"