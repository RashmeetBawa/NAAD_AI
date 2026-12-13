"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { motion, AnimatePresence } from "framer-motion";
import { ArrowRight, ArrowUpRight, ChevronDown } from "lucide-react";
import Screen from "@/components/Screen";
import Card from "@/components/ui/Card";
import Button from "@/components/ui/Button";
import Eyebrow from "@/components/ui/Eyebrow";
import Skeleton from "@/components/ui/Skeleton";
import Logo from "@/components/Logo";
import MemoryCard from "@/components/MemoryCard";
import MoodTrail from "@/components/MoodTrail";
import { COMPANIONS, MOODS, greeting, thoughtOfTheDay } from "@/lib/data";
import { useApp } from "@/lib/store";

export default function HomePage() {
  const { name, buddyName, companion, memories, moods, logMood, dayCount } = useApp();
  const [loading, setLoading] = useState(true);
  const [showMoods, setShowMoods] = useState(false);

  useEffect(() => {
    const t = setTimeout(() => setLoading(false), 650);
    return () => clearTimeout(t);
  }, []);

  const today = moods.find((m) => m.day === new Date().toISOString().slice(0, 10))?.mood;
  const active = COMPANIONS.find((c) => c.id === companion);
  const buddy = buddyName || active?.name || "your companion";

  return (
    <Screen>
      <header className="mb-9 flex items-start justify-between gap-4">
        <div>
          <Eyebrow>{greeting()}</Eyebrow>
          <h1 className="mt-2 font-display text-display">{name || "Friend"}</h1>
          <p className="mt-2 text-sm text-ink-mute">Day {dayCount()} with {buddy}</p>
        </div>
        <Logo size={58} className="mt-1" />
      </header>

      {/* Talking is the primary action — no decision needed first */}
      <Card className="mb-3">
        <h2 className="font-display text-[1.7rem] leading-tight tracking-[-0.02em]">
          {today ? "Feeling " + today.toLowerCase() + " today." : "What's on your mind?"}
        </h2>
        <p className="mt-1.5 text-[14.5px] leading-relaxed text-ink-mute">
          {today
            ? "Want to talk about it?"
            : "You don't need the right words. Just start anywhere and " + buddy + " will follow."}
        </p>

        <Link href="/chat" className="mt-5 block">
          <Button full>
            <span className="flex items-center justify-center gap-2">
              Start Talking <ArrowRight size={18} strokeWidth={2.2} />
            </span>
          </Button>
        </Link>

        {/* Mood check-in is optional and folded away */}
        <button
          onClick={() => setShowMoods((s) => !s)}
          className="mt-4 flex w-full items-center justify-center gap-1.5 text-[13px] font-medium text-ink-mute transition-colors hover:text-ink dark:hover:text-paper"
        >
          {today ? "Change how you're feeling" : "Or just tag how you feel"}
          <ChevronDown size={15} className={"transition-transform " + (showMoods ? "rotate-180" : "")} />
        </button>

        <AnimatePresence>
          {showMoods && (
            <motion.div
              initial={{ opacity: 0, height: 0 }}
              animate={{ opacity: 1, height: "auto" }}
              exit={{ opacity: 0, height: 0 }}
              className="overflow-hidden"
            >
              <div className="flex flex-wrap justify-center gap-2 pt-4">
                {MOODS.map((m) => {
                  const on = today === m.label;
                  return (
                    <motion.button
                      key={m.label}
                      whileTap={{ scale: 0.94 }}
                      onClick={() => logMood(m.label)}
                      className={
                        "rounded-full border px-4 py-2 text-[13.5px] font-medium transition-all " +
                        (on
                          ? "border-transparent text-ink shadow-soft"
                          : "border-black/[.06] bg-surface-sunk/60 text-ink-soft hover:bg-surface dark:border-night-line dark:bg-night-raised dark:text-ink-faint")
                      }
                      style={on ? { background: m.tone } : undefined}
                    >
                      {m.label}
                    </motion.button>
                  );
                })}
              </div>
            </motion.div>
          )}
        </AnimatePresence>
      </Card>

      <Card tone="sunk" className="mb-10">
        <div className="mb-4 flex items-baseline justify-between">
          <Eyebrow>This week</Eyebrow>
          <span className="text-xs text-ink-faint">{moods.length} check-ins</span>
        </div>
        <MoodTrail moods={moods} />
      </Card>

      <section className="mb-10">
        <div className="mb-3.5 flex items-baseline justify-between px-1">
          <h2 className="font-display text-[1.35rem] tracking-[-0.015em]">Things I Remember</h2>
          <Link href="/memory" className="flex items-center gap-0.5 text-[13px] font-medium text-moss-500 dark:text-moss-300">
            See all <ArrowUpRight size={14} />
          </Link>
        </div>

        <div className="space-y-2.5">
          {loading
            ? [0, 1, 2].map((i) => <Skeleton key={i} className="h-[104px]" />)
            : memories.slice(0, 3).map((m, i) => <MemoryCard key={m.id} memory={m} index={i} />)}

          {!loading && memories.length === 0 && (
            <Card tone="sunk" className="text-center text-sm text-ink-mute">
              Nothing saved yet. Start a conversation and I'll keep track.
            </Card>
          )}
        </div>
      </section>

      <section>
        <h2 className="mb-3.5 px-1 font-display text-[1.35rem] tracking-[-0.015em]">Today's Thought</h2>
        <Card tone="accent" className="overflow-hidden">
          <span className="absolute -right-6 -top-8 select-none font-display text-[7rem] leading-none text-moss-300/25">
            &ldquo;
          </span>
          <p className="relative font-display text-[1.3rem] leading-[1.45] tracking-[-0.01em]">
            {thoughtOfTheDay()}
          </p>
        </Card>
      </section>
    </Screen>
  );
}
