"use client";

import { useEffect, useRef, useState } from "react";
import { AnimatePresence, motion } from "framer-motion";
import {
  Mic,
  Video,
  ArrowUp,
  Volume2,
  VolumeX,
} from "lucide-react";

import BottomNav from "@/components/BottomNav";
import ChatBubble from "@/components/ChatBubble";
import TypingDots from "@/components/TypingDots";
import Waveform from "@/components/Waveform";
import VideoPreview from "@/components/VideoPreview";
import CompanionIcon from "@/components/CompanionIcon";
import Logo from "@/components/Logo";

import { COMPANIONS, PROMPTS } from "@/lib/data";
import { sendMessage } from "@/lib/api";
import { createRecognizer, speak, stopSpeaking } from "@/lib/speech";
import { useApp } from "@/lib/store";
import { cn } from "@/lib/cn";

import type { Message } from "@/types";

const makeMessageId = () =>
  `${Date.now()}-${Math.random().toString(36).slice(2)}`;

const SESSION = "local-session";

export default function ChatPage() {
  const { companion, voice, buddyName, name, set } = useApp();

  const active =
    COMPANIONS.find((c) => c.id === companion) ?? COMPANIONS[0];

  const buddy = buddyName || active.name;

  const [messages, setMessages] = useState<Message[]>([
    {
      id: "hello",
      role: "ai",
      text:
        "Hey" +
        (name ? " " + name : "") +
        ". I'm here. What's on your mind today?",
    },
  ]);

  const [draft, setDraft] = useState("");
  const [typing, setTyping] = useState(false);
  const [speaking, setSpeaking] = useState(false);
  const [listening, setListening] = useState(false);
  const [camera, setCamera] = useState(false);

  const feedRef = useRef<HTMLDivElement | null>(null);
  const recRef = useRef<ReturnType<typeof createRecognizer>>(null);
  const audioRef = useRef<HTMLAudioElement | null>(null);

  useEffect(() => {
    feedRef.current?.scrollTo({
      top: feedRef.current.scrollHeight,
      behavior: "smooth",
    });
  }, [messages, typing, camera]);

  useEffect(() => {
    return () => {
      stopSpeaking();
      audioRef.current?.pause();
    };
  }, []);

  // async function send(text: string) {
  //   const clean = text.trim();

  //   if (!clean || typing) return;

  //   // Add user message ONCE
  //   setMessages((m) => [
  //     ...m,
  //     {
  //       id: makeMessageId(),
  //       role: "user",
  //       text: clean,
  //     },
  //   ]);

  //   setDraft("");
  //   setTyping(true);

  //   try {
  //     // Send to FastAPI backend
  //     const res = await sendMessage(clean, active.id, SESSION);

  //     console.log("CHAT RESPONSE FROM BACKEND:", res);

  //     setTyping(false);

  //     // Add AI response ONCE
  //     setMessages((m) => [
  //       ...m,
  //       {
  //         id: makeMessageId(),
  //         role: "ai",
  //         text: res.reply,
  //       },
  //     ]);

  //     // Voice disabled
  //     if (!voice) return;

  //     setSpeaking(true);

  //     // Backend audio response
  //     if (res.audioUrl) {
  //       const audio = new Audio(res.audioUrl);

  //       audioRef.current = audio;

  //       audio.onended = () => {
  //         setSpeaking(false);
  //       };

  //       audio.onerror = () => {
  //         speak(
  //           res.reply,
  //           res.internal_emotion as any,
  //           () => setSpeaking(false)
  //         );
  //       };

  //       audio.play().catch(() => {
  //         speak(
  //           res.reply,
  //           res.internal_emotion as any,
  //           () => setSpeaking(false)
  //         );
  //       });
  //     } else {
  //       // Browser speech synthesis fallback
  //       speak(
  //         res.reply,
  //         res.internal_emotion as any,
  //         () => setSpeaking(false)
  //       );
  //     }
  //   } catch (error) {
  //     console.error("CHAT ERROR:", error);

  //     setTyping(false);

  //     setMessages((m) => [
  //       ...m,
  //       {
  //         id: makeMessageId(),
  //         role: "ai",
  //         text:
  //           "I couldn't reach the server just now. Try again in a moment.",
  //       },
  //     ]);
  //   }
  // }

  async function send(text: string) {
    console.log("🔥 SEND FUNCTION CALLED:", text);
    const clean = text.trim();

    if (!clean || typing) return;

    console.log("SENDING MESSAGE:", clean);

    // Add user message once
    const userMessage: Message = {
      id: makeMessageId(),
      role: "user",
      text: clean,
  };

  setMessages((m) => [...m, userMessage]);
  setDraft("");
  setTyping(true);

  try {
    const res = await sendMessage(clean, active.id, SESSION);

    console.log("CHAT RESPONSE FROM BACKEND:", res);
    console.log("NAAD REPLY:", res?.reply);

    // if (!res || !res.reply) {
    //   throw new Error("Backend returned an empty reply");
    // }

    console.log("FULL BACKEND RESPONSE:", JSON.stringify(res, null, 2));

    const aiMessage: Message = {
      id: makeMessageId(),
      role: "ai",
      text: res.reply,
    };

    setMessages((m) => [...m, aiMessage]);
    setTyping(false);

    // Voice is optional
    if (!voice) return;

    setSpeaking(true);

    if (res.audioUrl) {
      const audio = new Audio(res.audioUrl);
      audioRef.current = audio;

      audio.onended = () => {
        setSpeaking(false);
      };

      audio.onerror = () => {
        speak(
          res.reply,
          res.internal_emotion as any,
          () => setSpeaking(false)
        );
      };

      audio.play().catch(() => {
        speak(
          res.reply,
          res.internal_emotion as any,
          () => setSpeaking(false)
        );
      });
    } else {
      speak(
        res.reply,
        res.internal_emotion as any,
        () => setSpeaking(false)
      );
    }

  } catch (error) {
    console.error("CHAT ERROR:", error);

    setTyping(false);

    setMessages((m) => [
      ...m,
      {
        id: makeMessageId(),
        role: "ai",
        text: "I couldn't reach the server just now. Try again in a moment.",
      },
    ]);
  }
}

  function toggleMic() {
    if (listening) {
      recRef.current?.stop();
      setListening(false);
      return;
    }

    const rec = createRecognizer(
      (text) => send(text),
      () => setListening(false)
    );

    if (!rec) {
      setMessages((m) => [
        ...m,
        {
          id: makeMessageId(),
          role: "ai",
          text:
            "Voice input isn't supported in this browser. Try Chrome, or type instead.",
        },
      ]);

      return;
    }

    recRef.current = rec;
    rec.start();
    setListening(true);
  }

  const fresh = messages.length === 1;

  return (
    <div className="flex h-screen flex-col bg-surface dark:bg-night">
      {/* Top bar */}
      <header className="border-b border-black/[.06] bg-surface/80 backdrop-blur-xl dark:border-night-line dark:bg-night-surface/80">
        <div className="mx-auto flex max-w-xl items-center gap-3 px-5 py-3">
          {speaking ? (
            <Logo size={38} pulse />
          ) : (
            <span className="grid h-[38px] w-[38px] place-items-center rounded-full bg-moss-50 text-moss-500 dark:bg-night-raised dark:text-moss-300">
              <CompanionIcon
                id={active.id}
                className="h-[18px] w-[18px]"
              />
            </span>
          )}

          <div className="flex-1 leading-tight">
            <p className="text-[15px] font-medium tracking-[-0.01em]">
              {buddy}
            </p>

            {speaking ? (
              <Waveform label="Speaking" />
            ) : listening ? (
              <Waveform label="Listening" />
            ) : (
              <p className="flex items-center gap-1.5 text-[11px] text-ink-mute">
                <span className="h-[6px] w-[6px] rounded-full bg-moss-400" />
                Online
              </p>
            )}
          </div>

          <button
            aria-label={
              voice ? "Mute voice replies" : "Unmute voice replies"
            }
            onClick={() => {
              stopSpeaking();
              audioRef.current?.pause();
              setSpeaking(false);
              set({ voice: !voice });
            }}
            className="rounded-full p-2 text-ink-mute hover:bg-surface-sunk dark:hover:bg-night-raised"
          >
            {voice ? (
              <Volume2 size={18} />
            ) : (
              <VolumeX size={18} />
            )}
          </button>
        </div>
      </header>

      {/* Conversation */}
      <div
        ref={feedRef}
        className="no-scrollbar fade-edges flex-1 overflow-y-auto"
      >
        <div className="mx-auto flex max-w-xl flex-col gap-2.5 px-5 py-6">
          {messages.map((m) => (
            <ChatBubble key={m.id} message={m} />
          ))}

          {typing && <TypingDots />}
        </div>
      </div>

      {/* Conversation starters */}
      <AnimatePresence>
        {fresh && !typing && (
          <motion.div
            initial={{ opacity: 0, y: 8 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, height: 0 }}
            className="no-scrollbar mx-auto flex w-full max-w-xl gap-2 overflow-x-auto px-5 pb-3"
          >
            {PROMPTS.map((p) => (
              <button
                key={p}
                onClick={() => send(p)}
                className="shrink-0 rounded-full border border-black/[.06] bg-surface/80 px-4 py-2 text-[13px] text-ink-soft shadow-soft backdrop-blur-xl hover:bg-surface dark:border-night-line dark:bg-night-surface/80 dark:text-ink-faint"
              >
                {p}
              </button>
            ))}
          </motion.div>
        )}
      </AnimatePresence>

      {/* Camera */}
      <div className="mx-auto w-full max-w-xl">
        <AnimatePresence>
          {camera && (
            <VideoPreview onClose={() => setCamera(false)} />
          )}
        </AnimatePresence>
      </div>

      {/* Input */}
      <div className="sticky bottom-0 px-4 pb-[calc(5.5rem+env(safe-area-inset-bottom))]">
        <div className="mx-auto flex max-w-xl items-center gap-2 rounded-full border border-white/70 bg-surface/80 p-1.5 shadow-lift backdrop-blur-2xl dark:border-night-line dark:bg-night-surface/85">
          <input
            value={draft}
            onChange={(e) => setDraft(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter") {
                send(draft);
              }
            }}
            placeholder={
              listening
                ? "Listening…"
                : "Say what's on your mind"
            }
            className="min-w-0 flex-1 bg-transparent px-4 py-2.5 text-[15px] outline-none placeholder:text-ink-faint"
          />

          <button
            aria-label={
              listening ? "Stop recording" : "Record voice"
            }
            onClick={toggleMic}
            className={cn(
              "rounded-full p-2.5 transition-colors",
              listening
                ? "bg-moss-500 text-paper"
                : "text-ink-mute hover:bg-surface-sunk dark:hover:bg-night-raised"
            )}
          >
            <Mic size={18} />
          </button>

          <button
            aria-label={
              camera ? "Turn off camera" : "Turn on camera"
            }
            onClick={() => setCamera((c) => !c)}
            className={cn(
              "rounded-full p-2.5 transition-colors",
              camera
                ? "bg-moss-500 text-paper"
                : "text-ink-mute hover:bg-surface-sunk dark:hover:bg-night-raised"
            )}
          >
            <Video size={18} />
          </button>

          <motion.button
            whileTap={{ scale: 0.9 }}
            aria-label="Send message"
            onClick={() => send(draft)}
            disabled={!draft.trim() || typing}
            className="grid h-11 w-11 shrink-0 place-items-center rounded-full bg-moss-500 text-paper shadow-soft transition-opacity disabled:opacity-30 dark:bg-moss-300 dark:text-night"
          >
            <ArrowUp size={19} strokeWidth={2.4} />
          </motion.button>
        </div>
      </div>

      <BottomNav />
    </div>
  );
}


// "use client";

// import { useEffect, useRef, useState } from "react";
// import Link from "next/link";
// import { AnimatePresence, motion } from "framer-motion";
// import { ArrowLeft, Mic, Video, ArrowUp, Volume2, VolumeX } from "lucide-react";
// import BottomNav from "@/components/BottomNav";
// import ChatBubble from "@/components/ChatBubble";
// import TypingDots from "@/components/TypingDots";
// import Waveform from "@/components/Waveform";
// import VideoPreview from "@/components/VideoPreview";
// import CompanionIcon from "@/components/CompanionIcon";
// import Logo from "@/components/Logo";
// import { COMPANIONS, PROMPTS } from "@/lib/data";
// import { sendMessage } from "@/lib/api";
// import { createRecognizer, speak, stopSpeaking } from "@/lib/speech";
// import { useApp } from "@/lib/store";
// import { cn } from "@/lib/cn";
// import type { Message } from "@/types";

// const makeMessageId = () =>
//   `${Date.now()}-${Math.random().toString(36).slice(2)}`;

// const SESSION = "local-session";

// export default function ChatPage() {
//   const { companion, voice, buddyName, name, set } = useApp();
//   const active = COMPANIONS.find((c) => c.id === companion) ?? COMPANIONS[0];
//   const buddy = buddyName || active.name;

//   const [messages, setMessages] = useState<Message[]>([
//     { id: "hello", role: "ai", text: "Hey" + (name ? " " + name : "") + ". I'm here. What's on your mind today?" },
//   ]);
//   const [draft, setDraft] = useState("");
//   const [typing, setTyping] = useState(false);
//   const [speaking, setSpeaking] = useState(false);
//   const [listening, setListening] = useState(false);
//   const [camera, setCamera] = useState(false);

//   const feedRef = useRef<HTMLDivElement>(null);
//   const recRef = useRef<ReturnType<typeof createRecognizer>>(null);
//   const audioRef = useRef<HTMLAudioElement | null>(null);

//   useEffect(() => {
//     feedRef.current?.scrollTo({ top: feedRef.current.scrollHeight, behavior: "smooth" });
//   }, [messages, typing, camera]);

//   useEffect(() => () => { stopSpeaking(); audioRef.current?.pause(); }, []);

//   async function send(text: string) {
//     const clean = text.trim();
//     if (!clean || typing) return;

//     setMessages((m) => [...m, { id: makeMessageId(), role: "user", text: clean }]);
//     setDraft("");
//     setTyping(true);

//     try {
//       // const res = await sendMessage(clean, active.id, SESSION);
//       // setTyping(false);

//       // const res = await sendMessage(clean, active.id, SESSION);

//       // console.log("NAAD API RESPONSE:", res);

//       // setTyping(false);

//       const res = await sendMessage(clean, active.id, SESSION);

//       console.log("CHAT RESPONSE FROM BACKEND:", res);

//       console.log("CHAT RESPONSE:", res);

//       setTyping(false);

//       setMessages((m) => [
//         ...m,
//         {
//           id: makeMessageId(),
//           role: "ai",
//           text: res.reply,
//         },
// ]);
//       // setMessages((m) => [...m, { id: makeMessageId(), role: "ai", text: res.reply }]);

//       if (!voice) return;
//       setSpeaking(true);

//       if (res.audioUrl) {
//         const audio = new Audio(res.audioUrl);
//         audioRef.current = audio;
//         audio.onended = () => setSpeaking(false);
//         // audio.onerror = () => speak(res.reply, () => setSpeaking(false));
//         // audio.play().catch(() => speak(res.reply, () => setSpeaking(false)));
//         audio.onerror = () => speak(res.reply, res.internal_emotion, () => setSpeaking(false));
//         audio.play().catch(() => speak(res.reply, res.internal_emotion, () => setSpeaking(false)));
//       } else {
//         speak(res.reply, res.internal_emotion, () => setSpeaking(false));
//         // speak(res.reply, () => setSpeaking(false));
//       }
//     } catch {
//       setTyping(false);
//       setMessages((m) => [
//         ...m,
//         { id: makeMessageId(), role: "ai", text: "I couldn't reach the server just now. Try again in a moment." },
//       ]);
//     }
//   }

//   function toggleMic() {
//     if (listening) {
//       recRef.current?.stop();
//       setListening(false);
//       return;
//     }
//     const rec = createRecognizer((t) => send(t), () => setListening(false));
//     if (!rec) {
//       setMessages((m) => [
//         ...m,
//         { id: makeMessageId(), role: "ai", text: "Voice input isn't supported in this browser. Try Chrome, or type instead." },
//       ]);
//       return;
//     }
//     recRef.current = rec;
//     rec.start();
//     setListening(true);
//   }

//   const fresh = messages.length === 1;

//   return (
//     <div className="relative z-[2] flex h-[100dvh] flex-col">
//       {/* Top bar */}
//       <header className="sticky top-0 z-30 px-4 pt-3">
//         <div className="mx-auto flex max-w-xl items-center gap-3 rounded-full border border-white/70 bg-surface/75 py-2 pl-2 pr-3 shadow-soft backdrop-blur-2xl dark:border-night-line dark:bg-night-surface/80">
//           <Link href="/home" aria-label="Back to home" className="rounded-full p-2 text-ink-mute hover:bg-surface-sunk dark:hover:bg-night-raised">
//             <ArrowLeft size={19} />
//           </Link>

//           {speaking ? (
//             <Logo size={38} pulse />
//           ) : (
//             <span className="grid h-[38px] w-[38px] place-items-center rounded-full bg-moss-50 text-moss-500 dark:bg-night-raised dark:text-moss-300">
//               <CompanionIcon id={active.id} className="h-[18px] w-[18px]" />
//             </span>
//           )}

//           <div className="flex-1 leading-tight">
//             <p className="text-[15px] font-medium tracking-[-0.01em]">{buddy}</p>
//             {speaking ? (
//               <Waveform label="Speaking" />
//             ) : listening ? (
//               <Waveform label="Listening" />
//             ) : (
//               <p className="flex items-center gap-1.5 text-[11px] text-ink-mute">
//                 <span className="h-[6px] w-[6px] rounded-full bg-moss-400" /> Online
//               </p>
//             )}
//           </div>

//           <button
//             aria-label={voice ? "Mute voice replies" : "Unmute voice replies"}
//             onClick={() => { stopSpeaking(); audioRef.current?.pause(); setSpeaking(false); set({ voice: !voice }); }}
//             className="rounded-full p-2 text-ink-mute hover:bg-surface-sunk dark:hover:bg-night-raised"
//           >
//             {voice ? <Volume2 size={18} /> : <VolumeX size={18} />}
//           </button>
//         </div>
//       </header>

//       {/* Conversation */}
//       <div ref={feedRef} className="no-scrollbar fade-edges flex-1 overflow-y-auto">
//         <div className="mx-auto flex max-w-xl flex-col gap-2.5 px-5 py-6">
//           {messages.map((m) => <ChatBubble key={m.id} message={m} />)}
//           {typing && <TypingDots />}
//         </div>
//       </div>

//       {/* Conversation starters — only on an empty thread */}
//       <AnimatePresence>
//         {fresh && !typing && (
//           <motion.div
//             initial={{ opacity: 0, y: 8 }}
//             animate={{ opacity: 1, y: 0 }}
//             exit={{ opacity: 0, height: 0 }}
//             className="no-scrollbar mx-auto flex w-full max-w-xl gap-2 overflow-x-auto px-5 pb-3"
//           >
//             {PROMPTS.map((p) => (
//               <button
//                 key={p}
//                 onClick={() => send(p)}
//                 className="shrink-0 rounded-full border border-black/[.06] bg-surface/80 px-4 py-2 text-[13px] text-ink-soft shadow-soft backdrop-blur-xl hover:bg-surface dark:border-night-line dark:bg-night-surface/80 dark:text-ink-faint"
//               >
//                 {p}
//               </button>
//             ))}
//           </motion.div>
//         )}
//       </AnimatePresence>

//       {/* Camera lives inside the conversation */}
//       <div className="mx-auto w-full max-w-xl">
//         <AnimatePresence>{camera && <VideoPreview onClose={() => setCamera(false)} />}</AnimatePresence>
//       </div>

//       {/* Input */}
//       <div className="sticky bottom-0 px-4 pb-[calc(5.5rem+env(safe-area-inset-bottom))]">
//         <div className="mx-auto flex max-w-xl items-center gap-2 rounded-full border border-white/70 bg-surface/80 p-1.5 shadow-lift backdrop-blur-2xl dark:border-night-line dark:bg-night-surface/85">
//           <input
//             value={draft}
//             onChange={(e) => setDraft(e.target.value)}
//             onKeyDown={(e) => e.key === "Enter" && send(draft)}
//             placeholder={listening ? "Listening…" : "Say what's on your mind"}
//             className="min-w-0 flex-1 bg-transparent px-4 py-2.5 text-[15px] outline-none placeholder:text-ink-faint"
//           />

//           <button
//             aria-label={listening ? "Stop recording" : "Record voice"}
//             onClick={toggleMic}
//             className={cn(
//               "rounded-full p-2.5 transition-colors",
//               listening ? "bg-moss-500 text-paper" : "text-ink-mute hover:bg-surface-sunk dark:hover:bg-night-raised"
//             )}
//           >
//             <Mic size={18} />
//           </button>

//           <button
//             aria-label={camera ? "Turn off camera" : "Turn on camera"}
//             onClick={() => setCamera((c) => !c)}
//             className={cn(
//               "rounded-full p-2.5 transition-colors",
//               camera ? "bg-moss-500 text-paper" : "text-ink-mute hover:bg-surface-sunk dark:hover:bg-night-raised"
//             )}
//           >
//             <Video size={18} />
//           </button>

//           <motion.button
//             whileTap={{ scale: 0.9 }}
//             aria-label="Send message"
//             onClick={() => send(draft)}
//             disabled={!draft.trim()}
//             className="grid h-11 w-11 shrink-0 place-items-center rounded-full bg-moss-500 text-paper shadow-soft transition-opacity disabled:opacity-30 dark:bg-moss-300 dark:text-night"
//           >
//             <ArrowUp size={19} strokeWidth={2.4} />
//           </motion.button>
//         </div>
//       </div>

//       <BottomNav />
//     </div>
//   );
// }
