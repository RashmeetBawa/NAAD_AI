// "use client";

// import Link from "next/link";
// import { usePathname } from "next/navigation";
// import { motion } from "framer-motion";
// import { Home, MessageCircle, Sparkles, User } from "lucide-react";
// import { cn } from "@/lib/cn";

// const TABS = [
//   { href: "/home", label: "Home", icon: Home },
//   { href: "/chat", label: "Talk", icon: MessageCircle },
//   { href: "/memory", label: "Memory", icon: Sparkles },
//   { href: "/me", label: "Me", icon: User },
// ];

// export default function BottomNav() {
//   const path = usePathname();

//   return (
//     <nav className="fixed inset-x-0 bottom-0 z-40 px-4 pb-[max(1rem,env(safe-area-inset-bottom))] pt-2">
//       <div className="mx-auto flex max-w-sm items-stretch justify-between rounded-full border border-white/70 bg-surface/75 p-1.5 shadow-lift backdrop-blur-2xl dark:border-night-line dark:bg-night-surface/80">
//         {TABS.map(({ href, label, icon: Icon }) => {
//           const active = path === href;
//           return (
//             <Link
//               key={href}
//               href={href}
//               aria-current={active ? "page" : undefined}
//               className="relative flex flex-1 flex-col items-center gap-1 rounded-full py-2.5 text-[10px] font-medium tracking-wide"
//             >
//               {active && (
//                 <motion.span
//                   layoutId="nav-pill"
//                   className="absolute inset-0 -z-10 rounded-full bg-moss-500 dark:bg-moss-300"
//                   transition={{ type: "spring", stiffness: 420, damping: 34 }}
//                 />
//               )}
//               <Icon
//                 size={19}
//                 strokeWidth={active ? 2.2 : 1.7}
//                 className={active ? "text-paper dark:text-night" : "text-ink-mute dark:text-ink-faint"}
//               />
//               <span className={cn(active ? "text-paper dark:text-night" : "text-ink-mute dark:text-ink-faint")}>
//                 {label}
//               </span>
//             </Link>
//           );
//         })}
//       </div>
//     </nav>
//   );
// }

"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { motion } from "framer-motion";
import {
  Home,
  MessageCircle,
  Sparkles,
  User,
  ScanFace,
} from "lucide-react";
import { cn } from "@/lib/cn";

const TABS = [
  { href: "/home", label: "Home", icon: Home },
  { href: "/chat", label: "Talk", icon: MessageCircle },
  { href: "/face", label: "Face", icon: ScanFace },
  { href: "/memory", label: "Memory", icon: Sparkles },
  { href: "/me", label: "Me", icon: User },
];

export default function BottomNav() {
  const path = usePathname();

  return (
    <nav className="fixed inset-x-0 bottom-0 z-40 px-3 pb-[max(1rem,env(safe-area-inset-bottom))] pt-2">
      <div className="mx-auto flex max-w-md items-stretch justify-between rounded-full border border-white/70 bg-surface/75 p-1.5 shadow-lift backdrop-blur-2xl dark:border-night-line dark:bg-night-surface/80">
        {TABS.map(({ href, label, icon: Icon }) => {
          const active = path === href;

          return (
            <Link
              key={href}
              href={href}
              aria-current={active ? "page" : undefined}
              className="relative flex flex-1 flex-col items-center gap-1 rounded-full py-2.5 text-[10px] font-medium tracking-wide"
            >
              {active && (
                <motion.span
                  layoutId="nav-pill"
                  className="absolute inset-0 -z-10 rounded-full bg-moss-500 dark:bg-moss-300"
                  transition={{
                    type: "spring",
                    stiffness: 420,
                    damping: 34,
                  }}
                />
              )}

              <Icon
                size={19}
                strokeWidth={active ? 2.2 : 1.7}
                className={
                  active
                    ? "text-paper dark:text-night"
                    : "text-ink-mute dark:text-ink-faint"
                }
              />

              <span
                className={cn(
                  active
                    ? "text-paper dark:text-night"
                    : "text-ink-mute dark:text-ink-faint"
                )}
              >
                {label}
              </span>
            </Link>
          );
        })}
      </div>
    </nav>
  );
}