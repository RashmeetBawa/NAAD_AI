"use client";

import { motion } from "framer-motion";
import BottomNav from "@/components/BottomNav";

export default function Screen({
  children, nav = true, className,
}: { children: React.ReactNode; nav?: boolean; className?: string }) {
  return (
    <>
      <motion.main
        initial={{ opacity: 0, y: 10 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.45, ease: [0.2, 0.7, 0.3, 1] }}
        className={"relative z-[2] mx-auto w-full max-w-xl px-5 " + (nav ? "pb-32 pt-10 " : "") + (className ?? "")}
      >
        {children}
      </motion.main>
      {nav && <BottomNav />}
    </>
  );
}
