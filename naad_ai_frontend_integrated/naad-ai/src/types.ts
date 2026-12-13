export type CompanionId = "friend" | "mentor" | "coach" | "caring";

export type Companion = {
  id: CompanionId;
  name: string;
  line: string;
  bestFor: string;
  traits: string[];
  icon: CompanionId;
};

export type Memory = { id: string; title: string; detail: string; tag: string };

export type Message = { id: string; role: "user" | "ai"; text: string };

export type Account = {
  userId: string;
  password: string;
  institutionId: string;
  consent: boolean;
};
