
import cv2
import mediapipe as mp
import math

# Initialize MediaPipe
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# Webcam
cap = cv2.VideoCapture(0)


def distance(point1, point2):
    return math.sqrt(
        (point1.x - point2.x) ** 2 +
        (point1.y - point2.y) ** 2
    )


def recognize_gesture(hand_landmarks, handedness):
    lm = hand_landmarks.landmark

    # Determine which fingers are extended.
    # Index, middle, ring and little fingers.
    fingers = []

    for tip, pip in [(8, 6), (12, 10), (16, 14), (20, 18)]:
        fingers.append(lm[tip].y < lm[pip].y)

    # Thumb direction depends on the hand.
    if handedness == "Right":
        thumb_open = lm[4].x < lm[3].x
    else:
        thumb_open = lm[4].x > lm[3].x

    thumb_extended = thumb_open
    index, middle, ring, little = fingers

    # Count extended fingers
    finger_count = sum(fingers) + int(thumb_extended)

    # Gesture classification
    if finger_count == 0:
        return "FIST"

    elif finger_count == 5:
        return "OPEN PALM"

    elif thumb_extended and not any(fingers):
        return "THUMBS UP" if lm[4].y < lm[2].y else "THUMBS DOWN"

    elif index and middle and not ring and not little:
        return "VICTORY"

    elif index and not middle and not ring and not little:
        return "ONE FINGER"

    elif finger_count == 3:
        return "THREE FINGERS"

    elif finger_count == 4:
        return "FOUR FINGERS"

    return "UNKNOWN"


while cap.isOpened():

    success, frame = cap.read()

    if not success:
        print("Unable to access webcam")
        break

    # Mirror webcam
    frame = cv2.flip(frame, 1)

    # Convert BGR to RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Process hand landmarks
    results = hands.process(rgb_frame)

    if results.multi_hand_landmarks:

        for hand_landmarks, handedness_info in zip(
            results.multi_hand_landmarks,
            results.multi_handedness
        ):

            # Draw 21 landmarks
            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            handedness = handedness_info.classification[0].label

            # Recognize gesture
            gesture = recognize_gesture(
                hand_landmarks,
                handedness
            )

            # Display gesture
            cv2.putText(
                frame,
                gesture,
                (30, 60),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.2,
                (0, 255, 0),
                3
            )

    else:
        cv2.putText(
            frame,
            "No Hand Detected",
            (30, 60),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            2
        )

    cv2.imshow("VisionX - AI Gesture Recognition", frame)

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release()
hands.close()
cv2.destroyAllWindows()
