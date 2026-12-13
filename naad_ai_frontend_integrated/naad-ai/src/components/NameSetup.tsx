"use client";

import { useState } from "react";
import { motion } from "framer-motion";
import Button from "@/components/ui/Button";
import Field from "@/components/ui/Field";
import Eyebrow from "@/components/ui/Eyebrow";
import CompanionIcon from "@/components/CompanionIcon";
import { COMPANIONS } from "@/lib/data";
import type { CompanionId } from "@/types";

export default function NameSetup({
  companion, onDone, onBack,
}: { companion: CompanionId; onDone: (you: string, buddy: string) => void; onBack: () => void }) {
  const preset = COMPANIONS.find((c) => c.id === companion)!;
  const [you, setYou] = useState("");
  const [buddy, setBuddy] = useState(preset.name);
  const [error, setError] = useState<string>();

  function submit() {
    if (!you.trim()) return setError("I'd like to know what to call you");
    onDone(you.trim(), buddy.trim() || preset.name);
  }

  return (
    <motion.div
      initial={{ opacity: 0, y: 14 }}
      animate={{ opacity: 1, y: 0 }}
      className="mx-auto flex w-full max-w-md flex-col gap-7"
    >
      <div className="space-y-3">
        <Eyebrow>Step 2 of 2</Eyebrow>
        <h1 className="font-display text-[2.1rem] leading-[1.12] tracking-[-0.02em]">
          Let's get the names right.
        </h1>
        <p className="text-[15px] leading-relaxed text-ink-mute">
          Names make a conversation feel like yours. Both can be changed later.
        </p>
      </div>

      <div className="space-y-4">
        <Field
          label="What should I call you?"
          value={you}
          onChange={(v) => { setYou(v); setError(undefined); }}
          error={error}
          autoFocus
        />

        <Field
          label={"What would you like to call your " + preset.name.toLowerCase() + "?"}
          value={buddy}
          onChange={setBuddy}
          hint="Anything you like — a nickname works."
        />
      </div>

      {/* Live preview so the choice feels real */}
      <div className="rounded-4xl border border-white/70 bg-surface/80 p-5 shadow-soft backdrop-blur-xl dark:border-night-line dark:bg-night-surface/80">
        <Eyebrow>Preview</Eyebrow>
        <div className="mt-3.5 flex items-start gap-3">
          <span className="grid h-9 w-9 shrink-0 place-items-center rounded-full bg-moss-50 text-moss-500 dark:bg-night-raised dark:text-moss-300">
            <CompanionIcon id={companion} className="h-4 w-4" />
          </span>
          <div>
            <p className="text-[13px] font-medium">{buddy || preset.name}</p>
            <p className="mt-1 text-[14.5px] leading-relaxed text-ink-soft dark:text-ink-faint">
              Hey {you.trim() || "there"} — I'm here whenever you want to talk.
            </p>
          </div>
        </div>
      </div>

      <div className="space-y-2">
        <Button full onClick={submit}>Start</Button>
        <Button variant="quiet" full onClick={onBack}>Back</Button>
      </div>
    </motion.div>
  );
}
