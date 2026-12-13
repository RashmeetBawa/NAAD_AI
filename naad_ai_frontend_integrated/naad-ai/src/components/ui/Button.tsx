"use client";

import { motion } from "framer-motion";
import { cn } from "@/lib/cn";

export default function Button({
  children, onClick, variant = "primary", full, disabled, className, ariaLabel,
}: {
  children: React.ReactNode;
  onClick?: () => void;
  variant?: "primary" | "ghost" | "quiet";
  full?: boolean;
  disabled?: boolean;
  className?: string;
  ariaLabel?: string;
}) {
  return (
    <motion.button
      aria-label={ariaLabel}
      whileTap={disabled ? undefined : { scale: 0.975 }}
      whileHover={disabled ? undefined : { y: -1 }}
      transition={{ type: "spring", stiffness: 500, damping: 30 }}
      onClick={onClick}
      disabled={disabled}
      className={cn(
        "relative overflow-hidden rounded-full px-8 py-4 text-[15px] font-medium tracking-[-0.01em] disabled:opacity-40",
        full && "w-full",
        variant === "primary" &&
          "bg-moss-500 text-paper shadow-lift hover:bg-moss-600 dark:bg-moss-300 dark:text-night",
        variant === "ghost" &&
          "border border-white/70 bg-surface/80 text-ink shadow-soft backdrop-blur-xl hover:bg-surface dark:border-night-line dark:bg-night-surface/80 dark:text-paper",
        variant === "quiet" && "text-ink-mute hover:text-ink dark:hover:text-paper",
        className
      )}
    >
      {variant === "primary" && (
        <span className="pointer-events-none absolute inset-x-0 top-0 h-1/2 bg-gradient-to-b from-white/18 to-transparent" />
      )}
      <span className="relative">{children}</span>
    </motion.button>
  );
}
