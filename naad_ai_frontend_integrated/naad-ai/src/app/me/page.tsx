"use client";

import { useState } from "react";
import Link from "next/link";
import { ChevronRight, Moon, Volume2, Shield, Sparkles, Pencil } from "lucide-react";
import Screen from "@/components/Screen";
import Card from "@/components/ui/Card";
import Button from "@/components/ui/Button";
import Eyebrow from "@/components/ui/Eyebrow";
import CompanionIcon from "@/components/CompanionIcon";
import CompanionPicker from "@/components/CompanionPicker";
import Field from "@/components/ui/Field";
import { COMPANIONS } from "@/lib/data";
import { useApp } from "@/lib/store";

function Toggle({ on, onChange, label }: { on: boolean; onChange: (v: boolean) => void; label: string }) {
  return (
    <button
      role="switch"
      aria-checked={on}
      aria-label={label}
      onClick={() => onChange(!on)}
      className={
        "relative h-[30px] w-[52px] shrink-0 rounded-full transition-colors " +
        (on ? "bg-moss-500" : "bg-black/[.09] dark:bg-night-raised")
      }
    >
      <span
        className={
          "absolute top-1 h-[22px] w-[22px] rounded-full bg-white shadow-soft transition-all " +
          (on ? "left-[26px]" : "left-1")
        }
      />
    </button>
  );
}

function Row({ icon, title, hint, right }: { icon: React.ReactNode; title: string; hint?: string; right?: React.ReactNode }) {
  return (
    <div className="flex items-center gap-4 py-4">
      <span className="grid h-10 w-10 shrink-0 place-items-center rounded-2xl bg-moss-50 text-moss-500 dark:bg-night-raised dark:text-moss-300">
        {icon}
      </span>
      <div className="min-w-0 flex-1">
        <p className="font-medium tracking-[-0.01em]">{title}</p>
        {hint && <p className="truncate text-[13px] text-ink-mute">{hint}</p>}
      </div>
      {right}
    </div>
  );
}

export default function MePage() {
  const { name, buddyName, companion, account, voice, dark, memories, moods, dayCount, set } = useApp();
  const [editing, setEditing] = useState(false);
  const [switching, setSwitching] = useState(false);
  const active = COMPANIONS.find((c) => c.id === companion) ?? COMPANIONS[0];

  return (
    <Screen>
      <h1 className="mb-8 font-display text-display">Me</h1>

      <Card className="mb-3">
        <div className="flex items-center gap-4">
          <span className="grid h-16 w-16 shrink-0 place-items-center rounded-3xl bg-moss-500 font-display text-2xl text-paper shadow-soft dark:bg-moss-400">
            {name.charAt(0).toUpperCase()}
          </span>

          <div className="min-w-0 flex-1">
            {editing ? (
              <input
                autoFocus
                value={name}
                onChange={(e) => set({ name: e.target.value })}
                onBlur={() => setEditing(false)}
                onKeyDown={(e) => e.key === "Enter" && setEditing(false)}
                className="w-full rounded-2xl bg-surface-sunk px-3 py-2 outline-none dark:bg-night-raised"
              />
            ) : (
              <>
                <p className="truncate text-xl font-medium tracking-[-0.015em]">{name}</p>
                <p className="truncate text-[13px] text-ink-mute">
                  {account ? "@" + account.userId + " · " : ""}Day {dayCount()}
                </p>
              </>
            )}
          </div>

          <button aria-label="Edit name" onClick={() => setEditing(true)} className="rounded-full p-2 text-ink-mute hover:bg-surface-sunk dark:hover:bg-night-raised">
            <Pencil size={16} />
          </button>
        </div>

        <div className="mt-5 grid grid-cols-2 gap-2.5">
          {[
            { n: memories.length, l: "Memories" },
            { n: moods.length, l: "Check-ins" },
          ].map((s) => (
            <div key={s.l} className="rounded-3xl bg-surface-sunk/70 py-4 text-center dark:bg-night-raised/60">
              <p className="font-display text-2xl">{s.n}</p>
              <p className="text-eyebrow font-semibold uppercase text-ink-mute">{s.l}</p>
            </div>
          ))}
        </div>
      </Card>

      <Eyebrow>Companion</Eyebrow>
      <Card className="mb-6 mt-2.5 divide-y divide-black/[.05] py-0 dark:divide-night-line">
        <div onClick={() => setSwitching((s) => !s)} className="cursor-pointer">
          <Row
            icon={<CompanionIcon id={active.id} className="h-[18px] w-[18px]" />}
            title={buddyName || active.name}
            hint={active.name + " · " + active.line}
            right={<ChevronRight size={18} className={"text-ink-faint transition-transform " + (switching ? "rotate-90" : "")} />}
          />
        </div>

        <Row
          icon={<Volume2 size={17} strokeWidth={1.8} />}
          title="Voice replies"
          hint="Speak answers out loud"
          right={<Toggle on={voice} onChange={(v) => set({ voice: v })} label="Voice replies" />}
        />

        <Row
          icon={<Moon size={17} strokeWidth={1.8} />}
          title="Dark mode"
          hint="Easier on late nights"
          right={<Toggle on={dark} onChange={(v) => set({ dark: v })} label="Dark mode" />}
        />
      </Card>

      {switching && (
        <Card className="mb-6 space-y-5">
          <Field
            label="Companion's name"
            value={buddyName}
            onChange={(v) => set({ buddyName: v })}
            hint="Call them whatever feels right."
          />
          <CompanionPicker
            compact
            value={companion}
            onSelect={(id) => set({ companion: id })}
          />
        </Card>
      )}

      <Eyebrow>Your data</Eyebrow>
      <Card className="mb-6 mt-2.5 divide-y divide-black/[.05] py-0 dark:divide-night-line">
        <Link href="/memory" className="block">
          <Row
            icon={<Sparkles size={17} strokeWidth={1.8} />}
            title="Manage memories"
            hint={memories.length + " saved"}
            right={<ChevronRight size={18} className="text-ink-faint" />}
          />
        </Link>

        <Row icon={<Shield size={17} strokeWidth={1.8} />} title="Privacy" hint="Conversations stay on this device" />
      </Card>

      <Button variant="ghost" full onClick={() => { localStorage.clear(); location.href = "/"; }}>
        Clear everything and start over
      </Button>
    </Screen>
  );
}
