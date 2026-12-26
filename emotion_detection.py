import cv2
from deepface import DeepFace

# Start webcam
cap = cv2.VideoCapture(0)


if not cap.isOpened():
    print("Error: Could not access webcam.")
    exit()

print("VisionX Emotion Detection Started")
print("Press Q to exit.")

frame_count = 0
results = []

while True:
    ret, frame = cap.read()

    if not ret:
        print("Could not read webcam frame.")
        break

    frame_count += 1

    # Analyze every 10 frames to reduce processing
    if frame_count % 10 == 0:
        try:
            results = DeepFace.analyze(
                img_path=frame,
                actions=["emotion"],
                detector_backend="opencv",
                enforce_detection=False,
                silent=True
            )
        except Exception as error:
            print("Emotion detection error:", error)
            results = []

    # Display detected faces and emotions
    for face in results:
        region = face.get("region", {})
        x = region.get("x", 0)
        y = region.get("y", 0)
        w = region.get("w", 0)
        h = region.get("h", 0)

        emotion = face.get("dominant_emotion", "Unknown")
        confidence = face.get("emotion", {}).get(emotion, 0)

        
        if w > 0 and h > 0:
            cv2.rectangle(
                frame, (x, y), (x + w, y + h),
                (0, 255, 0), 2
            )

            label = f"{emotion}: {confidence:.1f}%"

            cv2.putText(
                frame, label, (x, max(y - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                (0, 255, 0), 2
            )

    cv2.imshow("VisionX - Emotion Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
