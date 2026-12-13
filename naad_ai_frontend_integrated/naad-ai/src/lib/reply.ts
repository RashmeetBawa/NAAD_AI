import type { CompanionId } from "@/types";

const OPENERS: Record<CompanionId, string[]> = {
  friend: ["Okay, tell me more.", "I'm right here.", "That sounds like a lot."],
  mentor: ["Let's slow this down a little.", "There's something useful in that.", "Worth sitting with."],
  coach: ["Good. Let's work with that.", "Noted. What's the next small step?", "You're closer than you think."],
  caring: ["Thank you for saying that out loud.", "That's okay to feel.", "I'm listening, take your time."],
};

const FOLLOW_UPS = [
  "What part of it feels heaviest right now?",
  "If today only had one small win in it, what would you want it to be?",
  "How long have you been carrying this one?",
  "Do you want to talk it through, or would you rather just be heard?",
];

const KEYWORDS: { match: RegExp; reply: string }[] = [
  { match: /anxious|nervous|scared|panic/i, reply: "Nervous usually means you care about the outcome. Let's take one breath before we plan anything." },
  { match: /interview|placement|exam|test/i, reply: "You mentioned the interview tomorrow. Want to run through how you'll open your introduction?" },
  { match: /tired|exhausted|sleep/i, reply: "Tired changes how everything looks. Nothing you decide right now has to be final." },
  { match: /sad|down|low|lonely/i, reply: "You don't have to explain why. I'll stay with you in it for a bit." },
  { match: /happy|good|great|excited/i, reply: "I like hearing that. What made the difference today?" },
  { match: /music|song/i, reply: "Music has been your reset button before. Maybe give yourself twenty minutes of it tonight." },
];

export function generateReply(text: string, companion: CompanionId) {
  const hit = KEYWORDS.find((k) => k.match.test(text));
  const opener = OPENERS[companion][Math.floor(Math.random() * 3)];
  const tail = FOLLOW_UPS[Math.floor(Math.random() * FOLLOW_UPS.length)];
  return hit ? hit.reply + " " + tail : opener + " " + tail;
}
