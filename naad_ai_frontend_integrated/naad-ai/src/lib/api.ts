/**
 * Backend connection for NAAD AI.
 *
 * Real backend:
 * NEXT_PUBLIC_USE_MOCK=false
 * NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
 */

import { SEED_MEMORIES } from "@/lib/data";
import { generateReply } from "@/lib/reply";
import type { CompanionId, Memory } from "@/types";

const BASE = (
  process.env.NEXT_PUBLIC_API_URL ?? "http://127.0.0.1:8000"
).replace(/\/$/, "");

const MOCK = process.env.NEXT_PUBLIC_USE_MOCK !== "false";

export type ChatResponse = {
  status?: string;
  reply: string;
  audioUrl?: string;
  memories?: Memory[];
  internal_emotion?: string;
  risk_score?: number;
};

async function request<T>(
  path: string,
  init?: RequestInit
): Promise<T> {
  const url = BASE + path;

  console.log("NAAD REQUEST URL:", url);

  const res = await fetch(url, {
    ...init,
    headers: {
      "Content-Type": "application/json",
      ...(init?.headers ?? {}),
    },
  });

  const raw = await res.text();

  console.log("NAAD RAW RESPONSE:", raw);

  if (!res.ok) {
    throw new Error(
      `${res.status} ${res.statusText}${raw ? `: ${raw}` : ""}`
    );
  }

  if (!raw) {
    throw new Error("Backend returned an empty response");
  }

  return JSON.parse(raw) as T;
}

const wait = (ms: number) =>
  new Promise((resolve) => setTimeout(resolve, ms));

export async function sendMessage(
  text: string,
  companion: CompanionId,
  sessionId: string
): Promise<ChatResponse> {
  if (MOCK) {
    await wait(900);

    return {
      status: "success",
      reply: generateReply(text, companion),
    };
  }

  const response = await request<ChatResponse>("/api/chat", {
    method: "POST",
    body: JSON.stringify({
      text,
    }),
  });

  console.log("NAAD PARSED RESPONSE:", response);

  return response;
}

export async function fetchMemories(): Promise<Memory[]> {
  if (MOCK) {
    await wait(500);
    return SEED_MEMORIES;
  }

  return request<Memory[]>("/api/memories");
}

export async function deleteMemory(id: string): Promise<void> {
  if (MOCK) return;

  await request<void>("/api/memories/" + id, {
    method: "DELETE",
  });
}