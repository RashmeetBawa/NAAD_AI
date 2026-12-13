"use client";

import { motion } from "framer-motion";
import { Check, Circle } from "lucide-react";
import { PASSWORD_RULES } from "@/lib/validate";

export default function PasswordRules({ value }: { value: string }) {
  return (
    <ul className="mt-2.5 grid grid-cols-2 gap-x-3 gap-y-1.5">
      {PASSWORD_RULES.map((r) => {
        const ok = r.test(value);
        return (
          <li key={r.label} className="flex items-center gap-1.5 text-[11.5px] leading-tight">
            <motion.span
              animate={{ scale: ok ? [1, 1.25, 1] : 1 }}
              transition={{ duration: 0.25 }}
              className={ok ? "text-moss-500 dark:text-moss-300" : "text-ink-faint"}
            >
              {ok ? <Check size={12} strokeWidth={3.2} /> : <Circle size={12} strokeWidth={2} />}
            </motion.span>
            <span className={ok ? "text-ink-soft dark:text-ink-faint" : "text-ink-faint"}>
              {r.label}
            </span>
          </li>
        );
      })}
    </ul>
  );
}
