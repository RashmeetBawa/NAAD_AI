"use client";

import { motion } from "framer-motion";
import { cn } from "@/lib/cn";
import type { Message } from "@/types";

export default function ChatBubble({ message }: { message: Message }) {
  const mine = message.role === "user";
  return (
    <motion.div
      initial={{ opacity: 0, y: 10, scale: 0.98 }}
      animate={{ opacity: 1, y: 0, scale: 1 }}
      transition={{ duration: 0.3, ease: [0.2, 0.7, 0.3, 1] }}
      className={cn("flex", mine ? "justify-end" : "justify-start")}
    >
      <div
        className={cn(
          "max-w-[82%] px-[18px] py-3 text-[15px] leading-[1.55] tracking-[-0.005em]",
          mine
            ? "rounded-[22px] rounded-br-[8px] bg-moss-500 text-paper shadow-soft dark:bg-moss-400"
            : "rounded-[22px] rounded-bl-[8px] border border-white/70 bg-surface/90 shadow-soft backdrop-blur-xl dark:border-night-line dark:bg-night-surface/90"
        )}
      >
        {message.text}
      </div>
    </motion.div>
  );
}
