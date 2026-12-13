"use client";

import { useState } from "react";
import { motion } from "framer-motion";
import { Check } from "lucide-react";
import Logo from "@/components/Logo";
import Button from "@/components/ui/Button";
import Field from "@/components/ui/Field";
import PasswordRules from "@/components/PasswordRules";
import { MOTTO } from "@/lib/data";
import { institutionOk, passwordOk } from "@/lib/validate";
import { cn } from "@/lib/cn";
import type { Account } from "@/types";

type Errors = Partial<Record<"userId" | "password" | "confirm" | "institutionId" | "consent", string>>;

export default function AuthScreen({
  existing, onDone,
}: { existing: Account | null; onDone: (a: Account) => void }) {
  const [mode, setMode] = useState<"signup" | "login">(existing ? "login" : "signup");
  const [userId, setUserId] = useState("");
  const [password, setPassword] = useState("");
  const [confirm, setConfirm] = useState("");
  const [institutionId, setInstitutionId] = useState("");
  const [consent, setConsent] = useState(false);
  const [errors, setErrors] = useState<Errors>({});

  const signup = mode === "signup";

  function submit() {
    const e: Errors = {};

    if (!signup) {
      if (!userId.trim()) e.userId = "Enter your user ID";
      if (!password) e.password = "Enter your password";
      if (!e.userId && !e.password) {
        if (existing?.userId !== userId.trim()) e.userId = "No account with that user ID";
        else if (existing.password !== password) e.password = "Password doesn't match";
      }
      setErrors(e);
      if (!Object.keys(e).length && existing) onDone(existing);
      return;
    }

    if (userId.trim().length < 3) e.userId = "At least 3 characters";
    else if (/\s/.test(userId)) e.userId = "No spaces allowed";
    if (!passwordOk(password)) e.password = "Password doesn't meet all four rules yet";
    if (confirm !== password) e.confirm = "Passwords don't match";
    if (!institutionOk(institutionId)) e.institutionId = "Use the format 23CS10482";
    if (!consent) e.consent = "You need to agree before continuing";

    setErrors(e);
    if (Object.keys(e).length) return;

    onDone({ userId: userId.trim(), password, institutionId: institutionId.trim().toUpperCase(), consent });
  }

  return (
    <motion.div
      initial={{ opacity: 0, y: 14 }}
      animate={{ opacity: 1, y: 0 }}
      exit={{ opacity: 0 }}
      transition={{ duration: 0.45 }}
      className="relative z-[2] mx-auto flex min-h-[100dvh] w-full max-w-md flex-col justify-center gap-8 px-6 py-14"
    >
      <header className="text-center">
        <Logo size={72} className="mx-auto" />
        <h1 className="mt-4 font-display text-[2.5rem] leading-none tracking-[-0.03em]">NAAD AI</h1>
        <p className="mx-auto mt-3.5 max-w-[19rem] text-[13px] leading-relaxed text-ink-mute">{MOTTO}</p>
      </header>

      {existing && (
        <div className="flex rounded-full border border-black/[.06] bg-surface-sunk/70 p-1 dark:border-night-line dark:bg-night-raised/60">
          {(["login", "signup"] as const).map((m) => (
            <button
              key={m}
              onClick={() => { setMode(m); setErrors({}); }}
              className={cn(
                "relative flex-1 rounded-full py-2.5 text-[13.5px] font-medium",
                mode === m ? "text-paper dark:text-night" : "text-ink-mute"
              )}
            >
              {mode === m && (
                <motion.span layoutId="auth-tab" className="absolute inset-0 -z-10 rounded-full bg-moss-500 dark:bg-moss-300" />
              )}
              {m === "login" ? "Sign in" : "New account"}
            </button>
          ))}
        </div>
      )}

      <div className="space-y-4">
        <Field
          label="User ID"
          value={userId}
          onChange={setUserId}
          error={errors.userId}
          hint={signup ? "This is how you'll sign in." : undefined}
          autoFocus
        />

        <div>
          <Field label="Password" type="password" value={password} onChange={setPassword} error={errors.password} />
          {signup && <PasswordRules value={password} />}
        </div>

        {signup && (
          <>
            <Field label="Confirm password" type="password" value={confirm} onChange={setConfirm} error={errors.confirm} />

            <Field
              label="Institution ID / Roll number"
              value={institutionId}
              onChange={(v) => setInstitutionId(v.toUpperCase().slice(0, 9))}
              error={errors.institutionId}
              hint="2 digits, 2-letter department code, then 5 digits — like 23CS10482"
            />

            <button
              onClick={() => { setConsent((c) => !c); setErrors((e) => ({ ...e, consent: undefined })); }}
              className="flex w-full items-start gap-3 rounded-2xl border border-black/[.06] bg-surface/70 p-4 text-left backdrop-blur-xl dark:border-night-line dark:bg-night-surface/70"
            >
              <span
                className={cn(
                  "mt-0.5 grid h-5 w-5 shrink-0 place-items-center rounded-md border transition-colors",
                  consent ? "border-moss-500 bg-moss-500 text-paper" : "border-black/20 dark:border-white/25"
                )}
              >
                {consent && <Check size={13} strokeWidth={3} />}
              </span>
              <span className="text-[13px] leading-relaxed text-ink-soft dark:text-ink-faint">
                I agree to share my user ID and institution ID with NAAD AI, and I understand my
                conversations are used to personalise my companion.
              </span>
            </button>

            {errors.consent && <p className="-mt-2 text-[12.5px] text-red-500">{errors.consent}</p>}
          </>
        )}
      </div>

      <div className="space-y-3">
        <Button full onClick={submit}>{signup ? "Create account" : "Sign in"}</Button>
        {!existing && <p className="text-center text-xs text-ink-faint">All fields are required.</p>}
      </div>
    </motion.div>
  );
}
