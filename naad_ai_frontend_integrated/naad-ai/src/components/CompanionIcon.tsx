import { HeartHandshake, Compass, Flame, Sprout } from "lucide-react";
import type { CompanionId } from "@/types";

const MAP = { friend: Sprout, mentor: Compass, coach: Flame, caring: HeartHandshake };

export default function CompanionIcon({ id, className }: { id: CompanionId; className?: string }) {
  const Icon = MAP[id];
  return <Icon className={className} strokeWidth={1.6} />;
}
