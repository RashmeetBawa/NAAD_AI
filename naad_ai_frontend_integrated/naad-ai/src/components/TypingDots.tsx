"use client";

import { motion } from "framer-motion";

export default function TypingDots() {
  return (
    <div className="flex w-fit items-center gap-1.5 rounded-[22px] rounded-bl-[8px] border border-white/70 bg-surface/90 px-5 py-4 shadow-soft backdrop-blur-xl dark:border-night-line dark:bg-night-surface/90">
      {[0, 1, 2].map((i) => (
        <motion.span
          key={i}
          className="h-[7px] w-[7px] rounded-full bg-moss-300"
          animate={{ opacity: [0.25, 1, 0.25], y: [0, -3.5, 0] }}
          transition={{ duration: 1.05, repeat: Infinity, delay: i * 0.15 }}
        />
      ))}
    </div>
  );
}
