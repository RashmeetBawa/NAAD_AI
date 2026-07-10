import time
import cv2
from insightface.app import FaceAnalysis
from engines.observation_engine import ObservationEngine


class VisionEngine:

    def __init__(self):

        print("Loading Vision AI...")

        self.app = FaceAnalysis(name="buffalo_l")
        self.app.prepare(ctx_id=0)

        self.observer = ObservationEngine()

        print("Vision Engine Ready!")

    def analyse(self):

        cap = cv2.VideoCapture(0)

        face_detected = False
        observation = {}

        print("📷 Observing user for 5 seconds...")

        start = time.time()

        while time.time() - start < 5:

            ret, frame = cap.read()

            if not ret:
                continue

            faces = self.app.get(frame)

            if len(faces) > 0:

                face_detected = True

                for face in faces:

                    observation = self.observer.analyse(True)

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
                        "Face Detected",
                        (box[0], box[1] - 10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8,
                        (0, 255, 0),
                        2
                    )

                    cv2.putText(
                        frame,
                        f"Eye Contact : {observation['eye_contact']}",
                        (box[0], box[3] + 25),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        (255, 255, 0),
                        2
                    )

                    cv2.putText(
                        frame,
                        f"Fatigue : {observation['fatigue']}",
                        (box[0], box[3] + 50),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        (255, 255, 0),
                        2
                    )

                    cv2.putText(
                        frame,
                        f"Smile : {observation['smile']}",
                        (box[0], box[3] + 75),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        (255, 255, 0),
                        2
                    )

                    cv2.putText(
                        frame,
                        f"Engagement : {observation['engagement']}",
                        (box[0], box[3] + 100),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        (255, 255, 0),
                        2
                    )

            cv2.imshow("NAAD Vision Engine", frame)
            cv2.waitKey(1)

        cap.release()
        cv2.destroyAllWindows()

        return {

            "engine": "Vision",

            "face_detected": face_detected,

            "camera_status": "Completed",

            "observation": observation

        }