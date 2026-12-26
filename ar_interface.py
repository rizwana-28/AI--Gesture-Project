
import cv2
import mediapipe as mp
import math

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot access webcam")
    exit()

trail = []

print("VisionX Gesture-Controlled AR Started")
print("Pinch fingers to resize the object.")
print("Press Q to exit.")

while True:
    ret, frame = cap.read()

    if not ret:
        break

    frame = cv2.flip(frame, 1)
    height, width, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:

        for hand in result.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                frame,
                hand,
                mp_hands.HAND_CONNECTIONS
            )

            # Thumb tip and index finger tip
            thumb = hand.landmark[4]
            index = hand.landmark[8]

            tx, ty = int(thumb.x * width), int(thumb.y * height)
            ix, iy = int(index.x * width), int(index.y * height)

            # Calculate distance between fingers
            distance = math.hypot(ix - tx, iy - ty)

            # Resize object based on pinch distance
            radius = max(15, min(70, int(distance / 2)))

            # Object position between fingers
            cx = (tx + ix) // 2
            cy = (ty + iy) // 2

            # Track index finger movement
            trail.append((ix, iy))

            if len(trail) > 20:
                trail.pop(0)

            for i in range(1, len(trail)):
                cv2.line(
                    frame,
                    trail[i - 1],
                    trail[i],
                    (255, 0, 255),
                    3
                )

            # Draw virtual object
            overlay = frame.copy()

            cv2.circle(
                overlay,
                (cx, cy),
                radius,
                (255, 0, 255),
                -1
            )

            frame = cv2.addWeighted(
                overlay, 0.3,
                frame, 0.7, 0
            )

            cv2.circle(
                frame,
                (cx, cy),
                radius,
                (255, 255, 255),
                3
            )

            # Display information
            cv2.putText(
                frame,
                "VISIONX AR OBJECT",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 255),
                2
            )

            cv2.putText(
                frame,
                f"Object Size: {radius}",
                (20, 75),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

            cv2.line(frame, (tx, ty), (ix, iy), (0, 255, 255), 2)

    else:
        trail.clear()

    cv2.imshow("VisionX - Interactive AR", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
hands.close()
cv2.destroyAllWindows()
