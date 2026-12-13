"use client";

import { useEffect, useState } from "react";
import { AnimatePresence } from "framer-motion";
import Screen from "@/components/Screen";
import Card from "@/components/ui/Card";
import Eyebrow from "@/components/ui/Eyebrow";
import Skeleton from "@/components/ui/Skeleton";
import MemoryCard from "@/components/MemoryCard";
import { fetchMemories, deleteMemory } from "@/lib/api";
import { useApp } from "@/lib/store";

export default function MemoryPage() {
  const { memories, removeMemory, set } = useApp();
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchMemories()
      .then((list) => set({ memories: list }))
      .catch(() => {})
      .finally(() => setLoading(false));
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  function forget(id: string) {
    removeMemory(id);
    deleteMemory(id).catch(() => {});
  }

  return (
    <Screen>
      <header className="mb-8">
        <Eyebrow>{memories.length} kept</Eyebrow>
        <h1 className="mt-2 font-display text-display">Things I Remember</h1>
        <p className="mt-3 max-w-sm text-[15px] leading-relaxed text-ink-mute">
          These shape how I talk to you. Remove anything you'd rather I forget.
        </p>
      </header>

      <div className="space-y-2.5">
        {loading ? (
          [0, 1, 2, 3].map((i) => <Skeleton key={i} className="h-[112px]" />)
        ) : (
          <AnimatePresence initial={false}>
            {memories.map((m, i) => (
              <MemoryCard key={m.id} memory={m} index={i} onDelete={forget} />
            ))}
          </AnimatePresence>
        )}

        {!loading && memories.length === 0 && (
          <Card tone="sunk" className="py-10 text-center">
            <p className="font-display text-xl">A clean slate</p>
            <p className="mx-auto mt-2 max-w-[16rem] text-sm text-ink-mute">
              Start a conversation and I'll hold on to what matters.
            </p>
          </Card>
        )}
      </div>
    </Screen>
  );
}
