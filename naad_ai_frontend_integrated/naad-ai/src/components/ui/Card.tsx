import { cn } from "@/lib/cn";

export default function Card({
  children, className, onClick, tone = "raised",
}: {
  children: React.ReactNode;
  className?: string;
  onClick?: () => void;
  tone?: "raised" | "sunk" | "accent";
}) {
  return (
    <div
      onClick={onClick}
      className={cn(
        "relative rounded-4xl border p-6 transition-shadow",
        tone === "raised" &&
          "border-white/70 bg-surface/85 shadow-soft backdrop-blur-xl dark:border-night-line dark:bg-night-surface/85",
        tone === "sunk" &&
          "border-black/[.04] bg-surface-sunk/70 shadow-press backdrop-blur-md dark:border-night-line dark:bg-night/60",
        tone === "accent" &&
          "border-moss-200/60 bg-moss-50/80 shadow-soft backdrop-blur-xl dark:border-moss-600/40 dark:bg-moss-700/25",
        onClick && "cursor-pointer hover:shadow-lift",
        className
      )}
    >
      {children}
    </div>
  );
}
