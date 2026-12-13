# NAAD AI — Frontend

Listening. Understanding. Growing with you.

## Run it

Needs Node.js 18.18+ (https://nodejs.org — get the LTS version).

```bash
npm install
npm run dev
```

Open http://localhost:3000

## Connect your backend

Everything that touches your API lives in **one file**: `src/lib/api.ts`.
Nothing else needs to change.

**Step 1** — open `.env.local` and set:

```
NEXT_PUBLIC_USE_MOCK=false
NEXT_PUBLIC_API_URL=https://your-api.com
```

**Step 2** — make sure your endpoints match the shapes below, or edit
`src/lib/api.ts` to match yours.

### `POST /chat`

Request:
```json
{ "message": "I have an interview tomorrow", "companion": "friend", "sessionId": "local-session" }
```

Response:
```json
{
  "reply": "That's a big one. How are you feeling about it?",
  "audioUrl": "https://.../reply.mp3",
  "memories": [{ "id": "m9", "title": "Interview tomorrow", "detail": "10:30 AM", "tag": "Upcoming" }]
}
```
`audioUrl` and `memories` are optional. With no `audioUrl`, the browser speaks the
text itself, so voice works either way.

### `GET /memories` → `Memory[]`
```json
[{ "id": "m1", "title": "Enjoys music", "detail": "Lo-fi while studying", "tag": "Comfort" }]
```

### `DELETE /memories/:id` → `204`

**Your backend must send CORS headers** allowing `http://localhost:3000`,
or the browser will block every request.

## Your logo

Two files in `public/`, both transparent PNGs made from your artwork:

- `naad-logo.png` — the wave mark on its own (square). Used everywhere.
- `naad-lockup.png` — mark + NAAD wordmark + tagline. Available via `<Logo lockup />`.

Replace either file, keep the name, and it updates across the whole app.

## Sign-up rules

Password must have 8+ characters, a letter, a number and a special character.
The rules tick off live as the user types.

Institution ID format: `23CS10482` — 2 digits, 2-letter department code, 5 digits.
To change it, edit `INSTITUTION_PATTERN` in `src/lib/validate.ts`.

## Accounts — read this

Sign-up is **frontend only**. The user ID, password, institution ID and consent
flag are stored in the browser via localStorage, in plain text. This is fine for
a demo, and **not safe for real users**.

When your backend is ready, move auth there:
- `POST /auth/signup` → `{ userId, password, institutionId, consent }`
- `POST /auth/login` → `{ userId, password }` → returns a token
- Store the token and send it as `Authorization: Bearer <token>` in `src/lib/api.ts`

## Screens

| Route | What it is |
|---|---|
| `/` | Splash → Sign up / Sign in → Companion → Names |
| `/home` | Greeting, mood check-in, week trail, memories, daily thought |
| `/chat` | The conversation — text, voice and camera all on one page |
| `/memory` | Things I Remember, with delete |
| `/me` | Name, companion, voice, dark mode, privacy |

## Where to change things

```
src/lib/api.ts       ← your backend (the only file that matters)
src/lib/data.ts      companions, moods, prompts, daily thoughts
src/lib/reply.ts     fake replies, used only when USE_MOCK=true
src/lib/store.tsx    app state (saved in the browser)
tailwind.config.ts   colours, shadows, motion
src/components/      reusable UI (ui/ holds the basics)
```

## Notes

- Mic and camera only work on `localhost` or `https`. That's a browser rule.
- Voice input needs Chrome or Edge. Other browsers get a text fallback.
- Dark mode, companion choice, moods and memories survive a refresh.
