
import cv2
import mediapipe as mp
import math
import time
from collections import deque

# ---------------------------------------
# 1. DEEPFACE IMPORT
# ---------------------------------------

try:
    from deepface import DeepFace
    DEEPFACE_AVAILABLE = True
    print("DeepFace loaded successfully.")
except Exception as error:
    DeepFace = None
    DEEPFACE_AVAILABLE = False
    print("DeepFace could not load:", error)
    print("Gesture and AR features can still run.")

# ---------------------------------------
# 2. MEDIAPIPE INITIALIZATION
# ---------------------------------------

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    model_complexity=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# ---------------------------------------
# 3. GESTURE RECOGNITION
# ---------------------------------------

def recognize_gesture(hand):
    lm = hand.landmark

    # Determine whether four fingers are extended
    index = lm[8].y < lm[6].y
    middle = lm[12].y < lm[10].y
    ring = lm[16].y < lm[14].y
    pinky = lm[20].y < lm[18].y

    fingers = [index, middle, ring, pinky]
    thumb_distance = math.dist(
        [lm[4].x, lm[4].y],
        [lm[8].x, lm[8].y]
    )

    # OK sign
    if thumb_distance < 0.045 and middle and ring and pinky:
        return "OK SIGN"

    # Open palm
    if all(fingers):
        return "OPEN PALM"

    # Fist
    if not any(fingers):
        if lm[4].y < lm[3].y:
            return "THUMBS UP"
        elif lm[4].y > lm[3].y:
            return "THUMBS DOWN"
        return "FIST"

    # Common finger gestures
    if index and middle and not ring and not pinky:
        return "VICTORY"

    if index and not middle and not ring and not pinky:
        return "ONE FINGER"

    if index and middle and ring and not pinky:
        return "THREE FINGERS"

    if index and middle and ring and pinky:
        return "FOUR FINGERS"

    return "UNKNOWN"


# ---------------------------------------
# 4. AR OBJECT DRAWING
# ---------------------------------------

def draw_ar_object(frame, x, y, radius, trail):

    # Draw fingertip movement trail
    for i in range(1, len(trail)):
        cv2.line(
            frame,
            trail[i - 1],
            trail[i],
            (255, 0, 255),
            3
        )

    # Create glowing object
    overlay = frame.copy()

    cv2.circle(
        overlay,
        (x, y),
        radius,
        (255, 0, 255),
        -1
    )

    frame = cv2.addWeighted(
        overlay, 0.30,
        frame, 0.70,
        0
    )

    # Object outline and center
    cv2.circle(
        frame,
        (x, y),
        radius,
        (255, 255, 255),
        3
    )

    cv2.circle(
        frame,
        (x, y),
        7,
        (255, 255, 255),
        -1
    )

    return frame


# ---------------------------------------
# 5. WEBCAM INITIALIZATION
# ---------------------------------------

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("ERROR: Webcam could not be opened.")
    hands.close()
    raise SystemExit

trail = deque(maxlen=20)

object_radius = 35
gesture_name = "DETECTING"
emotion_name = "WAITING"

frame_count = 0
emotion_interval = 20
last_emotion_time = 0

print("--------------------------------")
print("VISIONX INTEGRATED AI STARTED")
print("--------------------------------")
print("Hand gesture recognition: ON")
print("AR interface: ON")
print("Emotion detection:", DEEPFACE_AVAILABLE)
print("Press Q to exit.")

# ---------------------------------------
# 6. MAIN APPLICATION LOOP
# ---------------------------------------

try:
    while True:

        ret, frame = cap.read()

        if not ret:
            print("Unable to read webcam frame.")
            break

        frame = cv2.flip(frame, 1)

        height, width, _ = frame.shape
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        result = hands.process(rgb)

        frame_count += 1

        # --------------------------------
        # HAND GESTURE AND AR PROCESSING
        # --------------------------------

        if result.multi_hand_landmarks:

            for hand in result.multi_hand_landmarks:

                mp_draw.draw_landmarks(
                    frame,
                    hand,
                    mp_hands.HAND_CONNECTIONS
                )

                gesture_name = recognize_gesture(hand)

                # Index fingertip
                index_tip = hand.landmark[8]

                ix = int(index_tip.x * width)
                iy = int(index_tip.y * height)

                # Thumb fingertip
                thumb_tip = hand.landmark[4]

                tx = int(thumb_tip.x * width)
                ty = int(thumb_tip.y * height)

                # Calculate pinch distance
                distance = math.hypot(
                    ix - tx,
                    iy - ty
                )

                # Adjust virtual object size
                object_radius = max(
                    15,
                    min(70, int(distance / 2))
                )

                # Virtual object follows index finger
                trail.append((ix, iy))

                frame = draw_ar_object(
                    frame,
                    ix,
                    iy,
                    object_radius,
                    list(trail)
                )

                # Show pinch connection
                cv2.line(
                    frame,
                    (tx, ty),
                    (ix, iy),
                    (0, 255, 255),
                    2
                )

        else:
            gesture_name = "NO HAND DETECTED"
            trail.clear()

        # --------------------------------
        # FACIAL EMOTION DETECTION
        # --------------------------------

        if (
            DEEPFACE_AVAILABLE
            and frame_count % emotion_interval == 0
        ):

            try:
                analysis = DeepFace.analyze(
                    img_path=frame,
                    actions=["emotion"],
                    enforce_detection=False,
                    detector_backend="opencv",
                    silent=True
                )

                if isinstance(analysis, list):
                    analysis = analysis[0]

                emotion_name = analysis.get(
                    "dominant_emotion",
                    "Unknown"
                )

                last_emotion_time = time.time()

            except Exception as error:
                emotion_name = "Detection unavailable"
                print("Emotion detection error:", error)

        # --------------------------------
        # 7. DISPLAY INFORMATION
        # --------------------------------

        cv2.rectangle(
            frame,
            (10, 10),
            (440, 185),
            (25, 25, 25),
            -1
        )

        cv2.putText(
            frame,
            "VISIONX - INTEGRATED AI",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 255),
            2
        )

        cv2.putText(
            frame,
            "Gesture: " + gesture_name,
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            "Emotion: " + emotion_name,
            (20, 115),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 0),
            2
        )

        cv2.putText(
            frame,
            "AR Object Size: " + str(object_radius),
            (20, 150),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )

        cv2.putText(
            frame,
            "Press Q to exit",
            (20, height - 20),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )

        # Show integrated application
        cv2.imshow(
            "VisionX - Integrated AI System",
            frame
        )

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    cap.release()
    hands.close()
    cv2.destroyAllWindows()
    print("VisionX application closed.")
