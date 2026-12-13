"use client";

import { useRef, useState } from "react";
import { Mic, Volume2, VolumeX } from "lucide-react";

import NAADAvatar from "@/components/NAADAvatar";
import BottomNav from "@/components/BottomNav";
import { sendMessage } from "@/lib/api";
import {
  createRecognizer,
  speak,
  stopSpeaking,
} from "@/lib/speech";
import { useApp } from "@/lib/store";

const SESSION = "local-session";

type Emotion =
  | "Severe Sadness"
  | "Crisis Risk"
  | "Anxiety"
  | "Neutral"
  | "Happiness";

export default function FacePage() {
  const { companion, voice, set } = useApp();

  const [listening, setListening] = useState(false);
  const [speaking, setSpeaking] = useState(false);

  const [emotion, setEmotion] =
    useState<Emotion>("Neutral");

  const [reply, setReply] = useState(
    "I'm here. Talk to me whenever you're ready."
  );

  const recRef =
    useRef<ReturnType<typeof createRecognizer>>(null);

  async function ask(text: string) {
    const clean = text.trim();

    if (!clean || listening === false) {
      // We still allow calls from the recognizer.
    }
    if (!companion) {
        setReply("Please choose a companion first.");
        return;
        }

const res = await sendMessage(text, companion, SESSION);
    try {
      setReply("Thinking...");
        
      const res = await sendMessage(
        clean,
        companion,
        SESSION
      );

      console.log("FACE RESPONSE:", res);

      const nextEmotion =
        (res.internal_emotion as Emotion) || "Neutral";

      setEmotion(nextEmotion);
      setReply(res.reply);

      if (!voice) {
        setSpeaking(false);
        return;
      }

      setSpeaking(true);

      speak(
        res.reply,
        nextEmotion,
        () => {
          setSpeaking(false);
        }
      );
    } catch (error) {
      console.error("FACE CHAT ERROR:", error);

      setSpeaking(false);

      setReply(
        "I couldn't reach the server just now. Try again in a moment."
      );
    }
  }

  function toggleMic() {
    if (listening) {
      recRef.current?.stop();
      setListening(false);
      return;
    }

    const rec = createRecognizer(
      (text) => {
        setListening(false);
        ask(text);
      },
      () => {
        setListening(false);
      }
    );

    if (!rec) {
      setReply(
        "Voice input isn't supported in this browser. Try Chrome, or type instead."
      );
      return;
    }

    recRef.current = rec;

    setListening(true);
    rec.start();
  }

  function toggleVoice() {
    stopSpeaking();
    setSpeaking(false);

    set({
      voice: !voice,
    });
  }

  return (
    <div className="flex min-h-screen flex-col bg-surface dark:bg-night">
      {/* Header */}
      <header className="border-b border-black/[.06] bg-surface/80 backdrop-blur-xl dark:border-night-line dark:bg-night-surface/80">
        <div className="mx-auto flex w-full max-w-xl items-center justify-between px-5 py-4">
          <div>
            <p className="text-[11px] font-semibold uppercase tracking-[0.18em] text-moss-400 dark:text-moss-300">
              NAAD
            </p>

            <h1 className="mt-0.5 text-lg font-medium tracking-tight">
              Face to Face
            </h1>
          </div>

          <button
            onClick={toggleVoice}
            aria-label={
              voice
                ? "Mute NAAD"
                : "Unmute NAAD"
            }
            className="grid h-10 w-10 place-items-center rounded-full text-ink-mute hover:bg-surface-sunk dark:hover:bg-night-raised"
          >
            {voice ? (
              <Volume2 size={19} />
            ) : (
              <VolumeX size={19} />
            )}
          </button>
        </div>
      </header>

      {/* Avatar area */}
      {/* <main className="flex flex-1 flex-col items-center overflow-y-auto px-5 pb-32 pt-8"> */}
      <main className="flex flex-1 flex-col items-center overflow-y-auto pb-32 pt-8">
        <NAADAvatar
          emotion={emotion}
          speaking={speaking}
          listening={listening}
        />

        {/* Status */}
        <div className="mt-3 flex items-center gap-2 text-xs text-ink-mute">
          <span
            className={`h-2 w-2 rounded-full ${
              speaking || listening
                ? "bg-moss-500"
                : "bg-moss-300"
            }`}
          />

          {listening
            ? "Listening"
            : speaking
            ? "Speaking"
            : "Ready"}
        </div>

        {/* Response */}
        <div className="mt-7 w-full max-w-lg rounded-3xl border border-white/70 bg-surface/80 px-5 py-4 shadow-soft backdrop-blur-xl dark:border-night-line dark:bg-night-surface/80">
          <p className="text-center text-[15px] leading-relaxed text-ink-soft dark:text-ink-faint">
            {reply}
          </p>
        </div>

        {/* Microphone */}
        <button
          onClick={toggleMic}
          className={`mt-8 grid h-20 w-20 place-items-center rounded-full shadow-lift transition-transform active:scale-95 ${
            listening
              ? "bg-moss-500 text-paper"
              : "bg-moss-500 text-paper dark:bg-moss-300 dark:text-night"
          }`}
          aria-label={
            listening
              ? "Stop listening"
              : "Talk to NAAD"
          }
        >
          <Mic size={30} strokeWidth={2} />
        </button>

        <p className="mt-3 text-center text-xs text-ink-mute">
          {listening
            ? "I'm listening..."
            : "Tap the microphone to talk"}
        </p>
      </main>

      <BottomNav />
    </div>
  );
}