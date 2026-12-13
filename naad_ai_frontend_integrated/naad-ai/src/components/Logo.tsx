/**
 * Brand mark. To change it, replace /public/naad-logo.png (square, transparent).
 * /public/naad-lockup.png holds the full logo with the NAAD wordmark.
 */
export default function Logo({
  size = 96, lockup, pulse, className,
}: { size?: number; lockup?: boolean; pulse?: boolean; className?: string }) {
  return (
    <span
      className={"relative inline-grid place-items-center " + (className ?? "")}
      style={{ width: lockup ? "auto" : size, height: size }}
    >
      {pulse && (
        <span
          className="absolute inset-[-28%] animate-breathe rounded-full blur-lg"
          style={{ background: "radial-gradient(circle, rgba(45,178,168,.45), transparent 70%)" }}
        />
      )}
      <img
        src={lockup ? "/naad-lockup.png" : "/naad-logo.png"}
        alt="NAAD"
        className="relative h-full w-auto object-contain"
      />
    </span>
  );
}
