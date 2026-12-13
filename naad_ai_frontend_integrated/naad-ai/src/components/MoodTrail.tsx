"use client";

import { motion } from "framer-motion";
import { MOODS } from "@/lib/data";

/** Last 7 days as dots. Blank = a day not logged. Shows continuity, not judgement. */
export default function MoodTrail({ moods }: { moods: { day: string; mood: string }[] }) {
  const days = Array.from({ length: 7 }, (_, i) => {
    const d = new Date();
    d.setDate(d.getDate() - (6 - i));
    const key = d.toISOString().slice(0, 10);
    return {
      key,
      letter: ["S", "M", "T", "W", "T", "F", "S"][d.getDay()],
      tone: MOODS.find((m) => m.label === moods.find((x) => x.day === key)?.mood)?.tone,
    };
  });

  return (
    <div className="flex justify-between gap-1.5">
      {days.map((d, i) => (
        <div key={d.key} className="flex flex-1 flex-col items-center gap-2">
          <motion.span
            initial={{ scale: 0.6, opacity: 0 }}
            animate={{ scale: 1, opacity: 1 }}
            transition={{ delay: i * 0.04 }}
            className="h-8 w-full rounded-full border border-black/[.05] dark:border-white/10"
            style={{ background: d.tone ?? "transparent" }}
          />
          <span className="text-[10px] text-ink-faint">{d.letter}</span>
        </div>
      ))}
    </div>
  );
}
