"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { AnimatePresence, motion } from "framer-motion";
import Splash from "@/components/Splash";
import AuthScreen from "@/components/AuthScreen";
import CompanionPicker from "@/components/CompanionPicker";
import NameSetup from "@/components/NameSetup";
import { useApp } from "@/lib/store";
import type { Account, CompanionId } from "@/types";

type Step = "splash" | "auth" | "companion" | "names";

export default function Onboarding() {
  const router = useRouter();
  const { ready, account, onboarded, set } = useApp();
  const [step, setStep] = useState<Step>("splash");
  const [choice, setChoice] = useState<CompanionId | null>(null);

  useEffect(() => {
    const t = setTimeout(() => setStep("auth"), 10500);
    return () => clearTimeout(t);
  }, []);

  function afterAuth(a: Account) {
    set({ account: a, signedIn: true });
    if (onboarded) router.push("/home");
    else setStep("companion");
  }

  if (!ready) return <Splash />;

  return (
    <AnimatePresence mode="wait">
      {step === "splash" && <Splash key="splash" onSkip={() => setStep("auth")} />}

      {step === "auth" && <AuthScreen key="auth" existing={account} onDone={afterAuth} />}

      {step === "companion" && (
        <motion.div
          key="companion"
          initial={{ opacity: 0, y: 12 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0 }}
          className="relative z-[2] flex min-h-[100dvh] items-center px-6 py-14"
        >
          <CompanionPicker value={choice} onSelect={setChoice} onContinue={() => setStep("names")} />
        </motion.div>
      )}

      {step === "names" && choice && (
        <motion.div
          key="names"
          initial={{ opacity: 0, y: 12 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0 }}
          className="relative z-[2] flex min-h-[100dvh] items-center px-6 py-14"
        >
          <NameSetup
            companion={choice}
            onBack={() => setStep("companion")}
            onDone={(you, buddy) => {
              set({ companion: choice, name: you, buddyName: buddy, onboarded: true });
              router.push("/home");
            }}
          />
        </motion.div>
      )}
    </AnimatePresence>
  );
}
