import random


class ObservationEngine:

    def analyse(self, face_detected=True):

        if not face_detected:

            return {
                "eye_contact": "Unknown",
                "engagement": "Unknown",
                "fatigue": "Unknown",
                "smile": "Unknown"
            }

        return {

            "eye_contact": random.choice([
                "Good",
                "Average",
                "Poor"
            ]),

            "engagement": random.choice([
                "High",
                "Medium",
                "Low"
            ]),

            "fatigue": random.choice([
                "Low",
                "Medium",
                "High"
            ]),

            "smile": random.choice([
                "Frequent",
                "Occasional",
                "Rare"
            ])

        }