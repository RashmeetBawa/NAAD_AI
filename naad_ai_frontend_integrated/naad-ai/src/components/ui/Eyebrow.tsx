export default function Eyebrow({ children }: { children: React.ReactNode }) {
  return (
    <p className="text-eyebrow font-semibold uppercase text-ink-mute dark:text-ink-faint">
      {children}
    </p>
  );
}
