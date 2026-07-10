import time


class BehaviourEngine:

    def __init__(self):

        self.session_start = time.time()
        self.message_count = 0
        self.total_characters = 0
        self.reply_times = []
        self.last_message_time = None

    def record_message(self, message):

        now = time.time()

        if self.last_message_time is not None:
            self.reply_times.append(now - self.last_message_time)

        self.last_message_time = now
        self.message_count += 1
        self.total_characters += len(message)

    def analyse(self):

        duration = time.time() - self.session_start

        avg_reply = 0
        if self.reply_times:
            avg_reply = sum(self.reply_times) / len(self.reply_times)

        avg_length = 0
        if self.message_count:
            avg_length = self.total_characters / self.message_count

        findings = []

        if avg_reply > 20:
            findings.append("Long response pauses observed")

        if avg_length < 20:
            findings.append("Short responses observed")

        if not findings:
            findings.append("Communication behaviour appears consistent")

        return {
            "engine": "Behaviour",
            "confidence": 0.88,
            "findings": findings,
            "metrics": {
                "session_duration": round(duration, 1),
                "message_count": self.message_count,
                "average_reply_time": round(avg_reply, 2),
                "average_message_length": round(avg_length, 2),
            },
        }