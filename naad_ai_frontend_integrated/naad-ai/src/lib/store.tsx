"use client";

import { createContext, useContext, useEffect, useState } from "react";
import { SEED_MEMORIES } from "@/lib/data";
import type { Account, CompanionId, Memory } from "@/types";

type MoodEntry = { day: string; mood: string };

type State = {
  ready: boolean;
  account: Account | null;
  signedIn: boolean;
  name: string;
  buddyName: string;
  companion: CompanionId | null;
  memories: Memory[];
  moods: MoodEntry[];
  startedOn: string;
  voice: boolean;
  dark: boolean;
  onboarded: boolean;
};

type Store = State & {
  set: (patch: Partial<State>) => void;
  removeMemory: (id: string) => void;
  addMemory: (m: Memory) => void;
  logMood: (mood: string) => void;
  dayCount: () => number;
};

const today = () => new Date().toISOString().slice(0, 10);

const DEFAULTS: State = {
  ready: false,
  account: null,
  signedIn: false,
  name: "",
  buddyName: "",
  companion: null,
  memories: SEED_MEMORIES,
  moods: [],
  startedOn: today(),
  voice: true,
  dark: false,
  onboarded: false,
};

const Ctx = createContext<Store | null>(null);
const KEY = "naad-ai";

export function AppProvider({ children }: { children: React.ReactNode }) {
  const [state, setState] = useState<State>(DEFAULTS);

  useEffect(() => {
    try {
      const raw = localStorage.getItem(KEY);
      setState({ ...DEFAULTS, ...(raw ? JSON.parse(raw) : {}), ready: true });
    } catch {
      setState({ ...DEFAULTS, ready: true });
    }
  }, []);

  useEffect(() => {
    if (!state.ready) return;
    localStorage.setItem(KEY, JSON.stringify({ ...state, ready: false }));
    document.documentElement.classList.toggle("dark", state.dark);
  }, [state]);

  const value: Store = {
    ...state,
    set: (patch) => setState((s) => ({ ...s, ...patch })),
    removeMemory: (id) => setState((s) => ({ ...s, memories: s.memories.filter((m) => m.id !== id) })),
    addMemory: (m) => setState((s) => ({ ...s, memories: [m, ...s.memories] })),
    logMood: (mood) =>
      setState((s) => ({
        ...s,
        moods: [...s.moods.filter((x) => x.day !== today()), { day: today(), mood }].slice(-30),
      })),
    dayCount: () => Math.max(1, Math.floor((Date.now() - new Date(state.startedOn).getTime()) / 86400000) + 1),
  };

  return <Ctx.Provider value={value}>{children}</Ctx.Provider>;
}

export function useApp() {
  const ctx = useContext(Ctx);
  if (!ctx) throw new Error("useApp must be used inside AppProvider");
  return ctx;
}
