/** Slow-drifting light behind everything. Gives the app depth without adding clutter. */
export default function Atmosphere() {
  return (
    <div aria-hidden className="pointer-events-none fixed inset-0 -z-10 overflow-hidden">
      <span className="absolute -left-[20%] -top-[15%] h-[65vh] w-[65vh] animate-drift rounded-full bg-moss-200/55 blur-[110px] dark:bg-moss-500/25" />
      <span
        className="absolute -right-[18%] top-[22%] h-[55vh] w-[55vh] animate-drift rounded-full bg-[#E8D9BE]/70 blur-[120px] dark:bg-moss-600/20"
        style={{ animationDelay: "-9s" }}
      />
      <span
        className="absolute bottom-[-18%] left-[18%] h-[50vh] w-[50vh] animate-drift rounded-full bg-moss-100/80 blur-[100px] dark:bg-moss-400/12"
        style={{ animationDelay: "-17s" }}
      />
    </div>
  );
}
