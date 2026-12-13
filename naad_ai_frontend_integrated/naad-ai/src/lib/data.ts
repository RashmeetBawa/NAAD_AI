import type { Companion, Memory } from "@/types";

export const MOTTO =
  "Every Voice. Every Thought. Every Emotion Matters — No Matter How Big or Small.";

export const COMPANIONS: Companion[] = [
  {
    id: "friend",
    name: "Friend",
    line: "Casual, warm, always on your side.",
    bestFor: "you want company, not advice",
    traits: ["Talks like a mate", "Zero judgement", "Remembers small stuff"],
    icon: "friend",
  },
  {
    id: "mentor",
    name: "Mentor",
    line: "Thoughtful guidance when you're deciding.",
    bestFor: "you're stuck on a choice",
    traits: ["Asks better questions", "Weighs both sides", "Takes the long view"],
    icon: "mentor",
  },
  {
    id: "coach",
    name: "Coach",
    line: "Direct nudges that keep you moving.",
    bestFor: "you know what to do but aren't doing it",
    traits: ["Straight answers", "One small next step", "Keeps you honest"],
    icon: "coach",
  },
  {
    id: "caring",
    name: "Caring Companion",
    line: "Gentle, patient, here on the hard days.",
    bestFor: "today feels heavy",
    traits: ["Slow and gentle", "Sits with hard feelings", "Never rushes you"],
    icon: "caring",
  },
];

export const SEED_MEMORIES: Memory[] = [
  { id: "m1", title: "Preparing for placements", detail: "Aptitude rounds start this month.", tag: "Goal" },
  { id: "m2", title: "Enjoys music", detail: "Lo-fi while studying, ghazals at night.", tag: "Comfort" },
  { id: "m3", title: "Interview tomorrow", detail: "10:30 AM, first technical round.", tag: "Upcoming" },
  { id: "m4", title: "Sleeps late", detail: "Wants to shift bedtime before 1 AM.", tag: "Habit" },
];

export const MOODS = [
  { label: "Calm", tone: "#8FB39A" },
  { label: "Hopeful", tone: "#B8D2BE" },
  { label: "Okay", tone: "#D6CDB6" },
  { label: "Tired", tone: "#C9BFA6" },
  { label: "Anxious", tone: "#C8A97E" },
  { label: "Low", tone: "#A79B84" },
];

export const THOUGHTS = [
  "You don't have to feel ready to begin. Beginning is what makes you ready.",
  "Rest is not a reward for finishing. It's part of how you finish.",
  "A slow day is still a day you showed up for.",
  "You are allowed to change your mind about what matters.",
];

export const PROMPTS = [
  "I have an interview tomorrow",
  "I couldn't sleep again",
  "Something good happened today",
  "I'm behind on everything",
];

export const thoughtOfTheDay = () => THOUGHTS[new Date().getDate() % THOUGHTS.length];

export function greeting() {
  const h = new Date().getHours();
  if (h < 12) return "Good Morning";
  if (h < 17) return "Good Afternoon";
  return "Good Evening";
}
