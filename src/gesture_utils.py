import numpy as np
import mediapipe as mp

# Finger indices (tip landmarks)
FINGER_TIPS = [4, 8, 12, 16, 20]

def classify_gesture(hand_landmarks):
    landmarks = [(lm.x, lm.y) for lm in hand_landmarks.landmark]

    # Convert to numpy for easier math
    lm = np.array(landmarks)

    # Open Palm: All fingers extended
    if all(lm[tip][1] < lm[tip-2][1] for tip in FINGER_TIPS[1:]):
        return "Open Palm"

    # Fist: All fingers folded
    if all(lm[tip][1] > lm[tip-2][1] for tip in FINGER_TIPS[1:]):
        return "Fist"

    # Peace Sign: Index + Middle extended, rest folded
    if (lm[8][1] < lm[6][1] and lm[12][1] < lm[10][1] and
        lm[16][1] > lm[14][1] and lm[20][1] > lm[18][1]):
        return "Peace Sign"

    # Thumbs Up: Thumb extended, others folded
    if (lm[4][0] < lm[3][0] and  # thumb pointing left
        all(lm[tip][1] > lm[tip-2][1] for tip in FINGER_TIPS[1:])):
        return "Thumbs Up"

    return "Unknown"
