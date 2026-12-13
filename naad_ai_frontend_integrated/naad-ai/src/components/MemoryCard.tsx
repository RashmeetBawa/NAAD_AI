"use client";

import { motion } from "framer-motion";
import { Trash2 } from "lucide-react";
import type { Memory } from "@/types";

export default function MemoryCard({
  memory, onDelete, index = 0,
}: { memory: Memory; onDelete?: (id: string) => void; index?: number }) {
  return (
    <motion.div
      layout
      initial={{ opacity: 0, y: 12 }}
      animate={{ opacity: 1, y: 0 }}
      exit={{ opacity: 0, scale: 0.95, transition: { duration: 0.18 } }}
      transition={{ delay: index * 0.05, duration: 0.35 }}
      className="group relative overflow-hidden rounded-4xl border border-white/70 bg-surface/85 p-5 shadow-soft backdrop-blur-xl dark:border-night-line dark:bg-night-surface/85"
    >
      <span className="absolute inset-y-4 left-0 w-[3px] rounded-full bg-moss-300" />

      <div className="flex items-start gap-3 pl-3">
        <div className="flex-1">
          {/* <span className="text-eyebrow font-semibold uppercase text-moss-400 dark:text-moss-300">
            {memory.tag}
          </span>
          <p className="mt-1.5 font-medium leading-snug tracking-[-0.01em]">{memory.title}</p>
          <p className="mt-1 text-[13.5px] leading-relaxed text-ink-mute">{memory.detail}</p> */}

          <span className="text-eyebrow font-semibold uppercase text-moss-400 dark:text-moss-300">
            {memory.tag || "CONVERSATION"}
          </span>

          <p className="mt-1.5 font-medium leading-snug tracking-[-0.01em]">
            {memory.detail || "Conversation"}
          </p>

          <p className="mt-1 text-[13.5px] leading-relaxed text-ink-mute">
            Saved conversation
          </p>
        </div>

        {onDelete && (
          <button
            aria-label={"Forget: " + memory.title}
            onClick={() => onDelete(memory.id)}
            className="rounded-full p-2 text-ink-faint transition-colors hover:bg-surface-sunk hover:text-ink dark:hover:bg-night-raised dark:hover:text-paper"
          >
            <Trash2 size={17} strokeWidth={1.8} />
          </button>
        )}
      </div>
    </motion.div>
  );
}
