
import cv2
import mediapipe as mp
import math
from collections import Counter, deque

# MediaPipe setup
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.75,
    min_tracking_confidence=0.75
)

cap = cv2.VideoCapture(0)

# Store recent predictions for stable recognition
gesture_history = {}


def distance(p1, p2):
    return math.sqrt(
        (p1.x - p2.x) ** 2 +
        (p1.y - p2.y) ** 2 +
        (p1.z - p2.z) ** 2
    )


def recognize_gesture(hand_landmarks):
    lm = hand_landmarks.landmark

    wrist = lm[0]
    index_mcp = lm[5]

    # Estimate palm size for scale-independent comparisons
    palm_size = distance(wrist, lm[9])

    if palm_size < 0.001:
        return "UNKNOWN"

    # Detect four fingers using their distance from wrist
    finger_pairs = [
        (8, 6),    # Index
        (12, 10),  # Middle
        (16, 14),  # Ring
        (20, 18)   # Little
    ]

    fingers = []

    for tip, pip in finger_pairs:
        tip_distance = distance(lm[tip], wrist)
        pip_distance = distance(lm[pip], wrist)

        extended = tip_distance > pip_distance * 1.12
        fingers.append(extended)

    index, middle, ring, little = fingers

    # Thumb extension based on distance from index MCP
    thumb_tip_distance = distance(lm[4], index_mcp)
    thumb_ip_distance = distance(lm[3], index_mcp)

    thumb_extended = (
        thumb_tip_distance > thumb_ip_distance * 1.15
    )

    # OK sign: thumb and index fingertips close together
    thumb_index_gap = distance(lm[4], lm[8])

    if (
        thumb_index_gap < palm_size * 0.35
        and middle and ring and little
    ):
        return "OK SIGN"

    # Thumbs up / down
    if thumb_extended and not any(fingers):
        if lm[4].y < lm[2].y:
            return "THUMBS UP"
        elif lm[4].y > lm[2].y:
            return "THUMBS DOWN"

    # Gesture classification
    finger_count = sum(fingers) + int(thumb_extended)

    if finger_count == 0:
        return "FIST"

    elif finger_count == 5:
        return "OPEN PALM"

    elif index and middle and not ring and not little:
        return "VICTORY"

    elif index and not middle and not ring and not little:
        return "ONE FINGER"

    elif finger_count == 3:
        return "THREE FINGERS"

    elif finger_count == 4:
        return "FOUR FINGERS"

    return "UNKNOWN"


def stable_gesture(hand_id, prediction):
    if hand_id not in gesture_history:
        gesture_history[hand_id] = deque(maxlen=7)

    history = gesture_history[hand_id]
    history.append(prediction)

    most_common, count = Counter(history).most_common(1)[0]

    # Require at least 5 matching predictions
    if count >= 5:
        stability = count / len(history) * 100
        return most_common, stability

    return "DETECTING...", 0


try:
    while cap.isOpened():

        success, frame = cap.read()

        if not success:
            print("Webcam not available")
            break

        frame = cv2.flip(frame, 1)

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb)

        if results.multi_hand_landmarks:

            for hand_id, hand_landmarks in enumerate(
                results.multi_hand_landmarks
            ):

                mp_draw.draw_landmarks(
                    frame,
                    hand_landmarks,
                    mp_hands.HAND_CONNECTIONS
                )

                prediction = recognize_gesture(hand_landmarks)

                gesture, stability = stable_gesture(
                    hand_id, prediction
                )

                # Position label above the hand
                x = int(
                    min(p.x for p in hand_landmarks.landmark) *
                    frame.shape[1]
                )
                y = int(
                    min(p.y for p in hand_landmarks.landmark) *
                    frame.shape[0]
                )

                cv2.putText(
                    frame,
                    gesture,
                    (max(10, x), max(35, y - 15)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 255, 0),
                    2
                )

                if stability:
                    cv2.putText(
                        frame,
                        f"Stability: {stability:.0f}%",
                        (max(10, x), max(60, y + 15)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.5,
                        (255, 255, 0),
                        2
                    )

        else:
            cv2.putText(
                frame,
                "No Hand Detected",
                (30, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                2
            )

            gesture_history.clear()

        cv2.imshow(
            "VisionX - Improved Gesture Recognition",
            frame
        )

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    cap.release()
    hands.close()
    cv2.destroyAllWindows()
