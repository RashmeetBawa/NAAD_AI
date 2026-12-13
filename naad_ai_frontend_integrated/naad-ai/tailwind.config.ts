import type { Config } from "tailwindcss";

const config: Config = {
  darkMode: "class",
  content: ["./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        paper: { DEFAULT: "#F6F1E7", deep: "#EFE8DA" },
        surface: { DEFAULT: "#FFFDF8", sunk: "#F9F5EC" },
        moss: { 50: "#EFF5F0", 100: "#DCEADF", 200: "#B8D2BE", 300: "#8FB39A", 400: "#5F8E70", 500: "#3F6B4F", 600: "#2F5340", 700: "#233E30" },
        ink: { DEFAULT: "#1F2620", soft: "#4A544C", mute: "#7C857E", faint: "#AEB5AF" },
        night: { DEFAULT: "#0D110E", surface: "#151A16", raised: "#1D241F", line: "#28302A" },
      },
      fontFamily: {
        sans: ["Inter", "system-ui", "sans-serif"],
        display: ["Fraunces", "Georgia", "serif"],
      },
      fontSize: {
        eyebrow: ["0.6875rem", { lineHeight: "1", letterSpacing: "0.14em" }],
        display: ["2.75rem", { lineHeight: "1.05", letterSpacing: "-0.02em" }],
      },
      boxShadow: {
        soft: "0 1px 2px rgba(31,38,32,.04), 0 8px 24px -8px rgba(31,38,32,.10)",
        lift: "0 2px 4px rgba(31,38,32,.05), 0 20px 40px -16px rgba(31,38,32,.18)",
        press: "inset 0 1px 3px rgba(31,38,32,.09)",
        glow: "0 0 60px -12px rgba(63,107,79,.45)",
      },
      borderRadius: { "4xl": "1.75rem", "5xl": "2.25rem" },
      keyframes: {
        drift: {
          "0%,100%": { transform: "translate3d(0,0,0) scale(1)" },
          "33%": { transform: "translate3d(6%,-8%,0) scale(1.14)" },
          "66%": { transform: "translate3d(-7%,5%,0) scale(0.94)" },
        },
        breathe: {
          "0%,100%": { transform: "scale(1)", opacity: ".55" },
          "50%": { transform: "scale(1.09)", opacity: ".85" },
        },
        sheen: { to: { transform: "rotate(360deg)" } },
        shimmer: { to: { transform: "translateX(100%)" } },
        rise: { from: { opacity: "0", transform: "translateY(10px)" }, to: { opacity: "1", transform: "none" } },
      },
      animation: {
        drift: "drift 26s ease-in-out infinite",
        breathe: "breathe 6s ease-in-out infinite",
        sheen: "sheen 14s linear infinite",
        shimmer: "shimmer 1.6s infinite",
        rise: "rise .5s cubic-bezier(.2,.7,.3,1) both",
      },
    },
  },
  plugins: [],
};
export default config;
