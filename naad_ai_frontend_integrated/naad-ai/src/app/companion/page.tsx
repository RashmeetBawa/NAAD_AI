"use client";

import { useRef, useState } from "react";
import { Mic, Volume2, VolumeX } from "lucide-react";

import NAADAvatar from "@/components/NAADAvatar";
import BottomNav from "@/components/BottomNav";
import { sendMessage } from "@/lib/api";
import { createRecognizer, speak, stopSpeaking } from "@/lib/speech";
import { useApp } from "@/lib/store";

const SESSION = "local-session";

export default function CompanionPage() {
  const { companion, voice, set } = useApp();
//   const activeCompanion = companion ?? "default";
  const [listening, setListening] = useState(false);
  const [speaking, setSpeaking] = useState(false);
  const [emotion, setEmotion] = useState("Neutral");

  const [speechText, setSpeechText] = useState("");
  const [speechCharIndex, setSpeechCharIndex] = useState(0);
  const [reply, setReply] = useState("Tap the microphone and talk to me.");

  const recRef = useRef<ReturnType<typeof createRecognizer>>(null);

  async function ask(text: string) {
    const clean = text.trim();
    if (!clean) return;

    try {
    //   const res = await sendMessage(clean, companion, SESSION);
        if (!companion) {
            setReply("Please choose a companion first.");
            return;
            }

const res = await sendMessage(text, companion, SESSION);
      setReply(res.reply);
      setEmotion(res.internal_emotion ?? "Neutral");

      if (!voice) return;

      setSpeaking(true);

    //   speak(
    //     res.reply,
    //     (res.internal_emotion ?? "Neutral") as any,
    //     () => setSpeaking(false)
    //   );

    speak(
  res.reply,
  (res.internal_emotion ?? "Neutral") as any,
  () => {
    setSpeaking(false);
    setSpeechText("");
    setSpeechCharIndex(0);
  },
  {
    onStart: () => {
      setSpeaking(true);
      setSpeechText(res.reply);
      setSpeechCharIndex(0);
    },

    onBoundary: (charIndex, text) => {
      setSpeechText(text);
      setSpeechCharIndex(charIndex);
    },
  }
);
    } catch {
      setReply("I couldn't reach the server just now.");
      setSpeaking(false);
    }
  }

  function toggleMic() {
    if (listening) {
      recRef.current?.stop();
      setListening(false);
      return;
    }

    const rec = createRecognizer(
      (text) => ask(text),
      () => setListening(false)
    );

    if (!rec) {
      setReply("Voice input isn't supported in this browser.");
      return;
    }

    recRef.current = rec;
    rec.start();
    setListening(true);
  }

  return (
    <div className="flex min-h-screen flex-col bg-surface dark:bg-night">
      <div className="flex flex-1 flex-col items-center justify-center px-6">
        <NAADAvatar
          emotion={emotion as any}
          speaking={speaking}
          listening={listening}
          speechText={speechText}
            speechCharIndex={speechCharIndex}
        />

        <p className="mt-6 max-w-md text-center text-base leading-relaxed text-ink-soft">
          {reply}
        </p>

        <div className="mt-8 flex items-center gap-5">
          <button
            onClick={toggleMic}
            className={`grid h-16 w-16 place-items-center rounded-full ${
              listening
                ? "bg-moss-500 text-paper"
                : "bg-surface-secondary text-ink"
            } shadow-lift`}
            aria-label={listening ? "Stop listening" : "Talk to NAAD"}
          >
            <Mic size={26} />
          </button>

          <button
            onClick={() => {
              stopSpeaking();
              setSpeaking(false);
              set({ voice: !voice });
            }}
            className="grid h-14 w-14 place-items-center rounded-full bg-surface-secondary text-ink shadow-soft"
            aria-label={voice ? "Mute voice replies" : "Unmute voice replies"}
          >
            {voice ? <Volume2 size={22} /> : <VolumeX size={22} />}
          </button>
        </div>

        <p className="mt-4 text-xs text-ink-mute">
          Tap the microphone and speak naturally to NAAD.
        </p>
      </div>

      <BottomNav />
    </div>
  );
}