"use client";

import { useState } from "react";
import { Eye, EyeOff } from "lucide-react";
import { cn } from "@/lib/cn";

export default function Field({
  label, value, onChange, type = "text", hint, error, autoFocus,
}: {
  label: string;
  value: string;
  onChange: (v: string) => void;
  type?: "text" | "password";
  hint?: string;
  error?: string;
  autoFocus?: boolean;
}) {
  const [show, setShow] = useState(false);
  const isPassword = type === "password";

  return (
    <label className="block">
      <span className="text-eyebrow font-semibold uppercase text-ink-mute">{label}</span>

      <span className="relative mt-2 block">
        <input
          autoFocus={autoFocus}
          type={isPassword && !show ? "password" : "text"}
          value={value}
          onChange={(e) => onChange(e.target.value)}
          aria-invalid={!!error}
          className={cn(
            "w-full rounded-2xl border bg-surface/80 px-4 py-3.5 text-[15px] outline-none backdrop-blur-xl transition-colors placeholder:text-ink-faint",
            "dark:bg-night-surface/80",
            error
              ? "border-red-400/70 focus:border-red-500"
              : "border-black/[.07] focus:border-moss-400 dark:border-night-line dark:focus:border-moss-300",
            isPassword && "pr-12"
          )}
        />

        {isPassword && (
          <button
            type="button"
            aria-label={show ? "Hide password" : "Show password"}
            onClick={() => setShow((s) => !s)}
            className="absolute right-3 top-1/2 -translate-y-1/2 rounded-full p-2 text-ink-faint hover:text-ink-mute"
          >
            {show ? <EyeOff size={17} /> : <Eye size={17} />}
          </button>
        )}
      </span>

      {(error || hint) && (
        <span className={cn("mt-1.5 block text-[12.5px]", error ? "text-red-500" : "text-ink-faint")}>
          {error || hint}
        </span>
      )}
    </label>
  );
}
