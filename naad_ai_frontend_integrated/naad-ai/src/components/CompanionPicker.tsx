"use client";

import { AnimatePresence, motion } from "framer-motion";
import { Check } from "lucide-react";
import Button from "@/components/ui/Button";
import Eyebrow from "@/components/ui/Eyebrow";
import CompanionIcon from "@/components/CompanionIcon";
import { COMPANIONS } from "@/lib/data";
import { cn } from "@/lib/cn";
import type { CompanionId } from "@/types";

export default function CompanionPicker({
  value, onSelect, onContinue, compact,
}: {
  value: CompanionId | null;
  onSelect: (id: CompanionId) => void;
  onContinue?: () => void;
  compact?: boolean;
}) {
  return (
    <div className="mx-auto flex w-full max-w-md flex-col gap-6">
      {!compact && (
        <div className="space-y-3">
          <Eyebrow>Step 1 of 2</Eyebrow>
          <h1 className="font-display text-[2.1rem] leading-[1.12] tracking-[-0.02em]">
            Some days you need a friend.
            <br />
            Some days, a push.
          </h1>
          <p className="text-[15px] leading-relaxed text-ink-mute">
            Pick whoever you relate to most right now. You can change them whenever you like.
          </p>
        </div>
      )}

      <div className="space-y-2.5">
        {COMPANIONS.map((c, i) => {
          const active = value === c.id;
          return (
            <motion.div
              key={c.id}
              initial={{ opacity: 0, y: 12 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: i * 0.06, duration: 0.4 }}
              layout
            >
              <motion.button
                whileTap={{ scale: 0.99 }}
                onClick={() => onSelect(c.id)}
                className={cn(
                  "w-full overflow-hidden rounded-4xl border p-4 text-left transition-colors",
                  active
                    ? "border-moss-500 bg-moss-500 text-paper shadow-lift dark:border-moss-300 dark:bg-moss-400 dark:text-night"
                    : "border-white/70 bg-surface/80 shadow-soft backdrop-blur-xl hover:shadow-lift dark:border-night-line dark:bg-night-surface/80"
                )}
              >
                <div className="flex items-center gap-4">
                  <span
                    className={cn(
                      "grid h-12 w-12 shrink-0 place-items-center rounded-2xl",
                      active ? "bg-white/20" : "bg-moss-50 text-moss-500 dark:bg-night-raised dark:text-moss-300"
                    )}
                  >
                    <CompanionIcon id={c.id} className="h-[22px] w-[22px]" />
                  </span>

                  <span className="flex-1">
                    <span className="block font-medium tracking-[-0.01em]">{c.name}</span>
                    <span className={cn("mt-0.5 block text-[13px] leading-snug", active ? "opacity-85" : "text-ink-mute")}>
                      {c.line}
                    </span>
                  </span>

                  {active && <Check size={19} strokeWidth={2.4} />}
                </div>

                <AnimatePresence>
                  {active && (
                    <motion.div
                      initial={{ opacity: 0, height: 0 }}
                      animate={{ opacity: 1, height: "auto" }}
                      exit={{ opacity: 0, height: 0 }}
                      transition={{ duration: 0.3 }}
                    >
                      <div className="mt-4 border-t border-white/25 pt-4">
                        <p className="text-[12px] font-medium uppercase tracking-[0.1em] opacity-70">
                          Best when {c.bestFor}
                        </p>

                        <div className="mt-3 flex flex-wrap gap-1.5">
                          {c.traits.map((t, ti) => (
                            <motion.span
                              key={t}
                              initial={{ opacity: 0, scale: 0.9 }}
                              animate={{ opacity: 1, scale: 1 }}
                              transition={{ delay: 0.08 + ti * 0.06 }}
                              className="rounded-full bg-white/20 px-3 py-1.5 text-[12.5px]"
                            >
                              {t}
                            </motion.span>
                          ))}
                        </div>
                      </div>
                    </motion.div>
                  )}
                </AnimatePresence>
              </motion.button>
            </motion.div>
          );
        })}
      </div>

      {onContinue && <Button full disabled={!value} onClick={onContinue}>Continue</Button>}
    </div>
  );
}
