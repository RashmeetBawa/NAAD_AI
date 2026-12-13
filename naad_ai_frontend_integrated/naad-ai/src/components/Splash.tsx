"use client";

import { useEffect, useState } from "react";
import { motion } from "framer-motion";
import Logo from "@/components/Logo";
import { MOTTO } from "@/lib/data";

/** Lines fall in one at a time, top to bottom, like a breath being taken. */
const STORY = [
  "Everyone experiences moments when they simply need someone to listen.",
  "NAAD is your personal AI companion that listens without judgment,",
  "remembers what matters to you, understands your journey over time,",
  "and offers thoughtful support whenever you need it.",
  "It isn't here to replace the people in your life —",
  "it exists to help you feel heard, understood, and supported,",
  "every step of the way.",
];

export default function Splash({ onSkip }: { onSkip?: () => void }) {
  const [showSkip, setShowSkip] = useState(false);

  useEffect(() => {
    const t = setTimeout(() => setShowSkip(true), 2200);
    return () => clearTimeout(t);
  }, []);

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      exit={{ opacity: 0, filter: "blur(8px)" }}
      transition={{ duration: 0.7 }}
      className="relative z-[2] flex min-h-[100dvh] flex-col items-center justify-center gap-8 px-7 py-14 text-center"
    >
      <motion.div
        initial={{ scale: 0.8, opacity: 0 }}
        animate={{ scale: 1, opacity: 1 }}
        transition={{ duration: 1.2, ease: [0.2, 0.7, 0.3, 1] }}
      >
        <Logo size={126} pulse />
      </motion.div>

      <motion.h1
        initial={{ opacity: 0, y: -10 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.5, duration: 0.8 }}
        className="font-display text-[3rem] leading-none tracking-[-0.03em]"
      >
        NAAD AI
      </motion.h1>

      <motion.p
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 1.1, duration: 0.9 }}
        className="font-display text-[1.35rem] tracking-[-0.01em] text-moss-500 dark:text-moss-300"
      >
        Welcome to NAAD.
      </motion.p>

      <div className="max-w-[26rem] space-y-1.5">
        {STORY.map((line, i) => (
          <motion.p
            key={line}
            initial={{ opacity: 0, y: -14, filter: "blur(4px)" }}
            animate={{ opacity: 1, y: 0, filter: "blur(0px)" }}
            transition={{ delay: 1.8 + i * 0.85, duration: 0.9, ease: [0.2, 0.7, 0.3, 1] }}
            className="text-[14.5px] leading-relaxed text-ink-soft dark:text-ink-faint"
          >
            {line}
          </motion.p>
        ))}
      </div>

      <motion.p
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 8.2, duration: 1 }}
        className="max-w-sm text-[12.5px] leading-relaxed text-ink-mute"
      >
        {MOTTO}
      </motion.p>

      {onSkip && (
        <motion.button
          initial={{ opacity: 0 }}
          animate={{ opacity: showSkip ? 1 : 0 }}
          transition={{ duration: 0.5 }}
          onClick={onSkip}
          className="absolute bottom-8 text-[13px] font-medium text-ink-mute underline-offset-4 hover:underline"
        >
          Skip
        </motion.button>
      )}
    </motion.div>
  );
}
