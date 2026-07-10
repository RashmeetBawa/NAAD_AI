from insightface.app import FaceAnalysis
import cv2

print("Loading AI Model...")

app = FaceAnalysis(name="buffalo_l")
app.prepare(ctx_id=0)

print("Model Loaded!")

cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    faces = app.get(frame)

    for face in faces:

        box = face.bbox.astype(int)

        cv2.rectangle(
            frame,
            (box[0], box[1]),
            (box[2], box[3]),
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            "Face",
            (box[0], box[1]-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0,255,0),
            2
        )

    cv2.imshow("NAAD Vision Engine", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()