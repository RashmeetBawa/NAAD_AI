"use client";

import { motion } from "framer-motion";

const BARS = [0.45, 0.8, 1, 0.62, 0.92, 0.5, 0.85, 0.6];

export default function Waveform({ label }: { label?: string }) {
  return (
    <div className="flex items-center gap-2.5 text-[11px] text-ink-mute dark:text-ink-faint">
      <div className="flex h-4 items-center gap-[2.5px]">
        {BARS.map((h, i) => (
          <motion.span
            key={i}
            className="w-[2.5px] rounded-full bg-moss-400 dark:bg-moss-300"
            animate={{ height: [4, 16 * h, 4] }}
            transition={{ duration: 0.8, repeat: Infinity, delay: i * 0.08, ease: "easeInOut" }}
          />
        ))}
      </div>
      {label}
    </div>
  );
}
