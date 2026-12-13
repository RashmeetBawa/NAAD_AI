export type VoiceEmotion =
  | "Severe Sadness"
  | "Crisis Risk"
  | "Anxiety"
  | "Neutral"
  | "Happiness";

type SpeakOptions = {
  onBoundary?: (charIndex: number, text: string) => void;
  onStart?: () => void;
  onEnd?: () => void;
};

export function speak(
  text: string,
  emotion: VoiceEmotion = "Neutral",
  onEnd?: () => void,
  options?: SpeakOptions
) {
  if (typeof window === "undefined" || !window.speechSynthesis) {
    onEnd?.();
    options?.onEnd?.();
    return;
  }

  window.speechSynthesis.cancel();

  const u = new SpeechSynthesisUtterance(text);

  /*
   * NAAD voice personality.
   */
  switch (emotion) {
    case "Severe Sadness":
      u.rate = 0.84;
      u.pitch = 0.90;
      u.volume = 0.88;
      break;

    case "Crisis Risk":
      u.rate = 0.78;
      u.pitch = 0.92;
      u.volume = 0.85;
      break;

    case "Anxiety":
      u.rate = 0.82;
      u.pitch = 0.96;
      u.volume = 0.88;
      break;

    case "Happiness":
      u.rate = 1.02;
      u.pitch = 1.08;
      u.volume = 1.0;
      break;

    case "Neutral":
    default:
      u.rate = 0.94;
      u.pitch = 1.0;
      u.volume = 0.95;
      break;
  }

  u.onstart = () => {
    options?.onStart?.();
  };

  /*
   * IMPORTANT:
   *
   * Browser speech synthesis can report word/character
   * boundaries. We use those to drive the avatar's mouth.
   */
  u.onboundary = (event: SpeechSynthesisEvent) => {
    options?.onBoundary?.(
      event.charIndex ?? 0,
      text
    );
  };

  u.onend = () => {
    onEnd?.();
    options?.onEnd?.();
  };

  u.onerror = () => {
    onEnd?.();
    options?.onEnd?.();
  };

  window.speechSynthesis.speak(u);
}

export function stopSpeaking() {
  if (
    typeof window !== "undefined" &&
    window.speechSynthesis
  ) {
    window.speechSynthesis.cancel();
  }
}

type Recognizer = {
  start: () => void;
  stop: () => void;
} | null;

export function createRecognizer(
  onResult: (text: string) => void,
  onEnd: () => void
): Recognizer {
  if (typeof window === "undefined") return null;

  const W = window as unknown as {
    SpeechRecognition?: any;
    webkitSpeechRecognition?: any;
  };

  const SR =
    W.SpeechRecognition ||
    W.webkitSpeechRecognition;

  if (!SR) return null;

  const rec = new SR();

  rec.lang = "en-US";
  rec.interimResults = false;
  rec.maxAlternatives = 1;

  rec.onresult = (e: any) => {
    onResult(
      e.results[0][0].transcript as string
    );
  };

  rec.onerror = () => onEnd();
  rec.onend = () => onEnd();

  return rec;
}


/** Browser speech helpers. All optional — the app works if they are unsupported. */

// export function speak(text: string, onEnd?: () => void) {
//   if (typeof window === "undefined" || !window.speechSynthesis) {
//     onEnd?.();
//     return;
//   }
//   window.speechSynthesis.cancel();
//   const u = new SpeechSynthesisUtterance(text);
//   u.rate = 0.96;
//   u.pitch = 1.02;
//   u.onend = () => onEnd?.();
//   u.onerror = () => onEnd?.();
//   window.speechSynthesis.speak(u);
// }

// export type VoiceEmotion =
//   | "Severe Sadness"
//   | "Crisis Risk"
//   | "Anxiety"
//   | "Neutral"
//   | "Happiness";

// export function speak(
//   text: string,
//   emotion: VoiceEmotion = "Neutral",
//   onEnd?: () => void
// ) {
//   if (typeof window === "undefined" || !window.speechSynthesis) {
//     onEnd?.();
//     return;
//   }

//   window.speechSynthesis.cancel();

//   const u = new SpeechSynthesisUtterance(text);

//   /*
//    * NAAD voice personality.
//    *
//    * These settings affect HOW the response is delivered.
//    * The emotion itself is never shown to the user.
//    */
//   switch (emotion) {
//     case "Severe Sadness":
//       u.rate = 0.84;
//       u.pitch = 0.90;
//       u.volume = 0.88;
//       break;

//     case "Crisis Risk":
//       u.rate = 0.78;
//       u.pitch = 0.92;
//       u.volume = 0.85;
//       break;

//     case "Anxiety":
//       u.rate = 0.82;
//       u.pitch = 0.96;
//       u.volume = 0.88;
//       break;

//     case "Happiness":
//       u.rate = 1.02;
//       u.pitch = 1.08;
//       u.volume = 1.0;
//       break;

//     case "Neutral":
//     default:
//       u.rate = 0.94;
//       u.pitch = 1.0;
//       u.volume = 0.95;
//       break;
//   }

//   u.onend = () => onEnd?.();
//   u.onerror = () => onEnd?.();

//   window.speechSynthesis.speak(u);
// }

// export function stopSpeaking() {
//   if (typeof window !== "undefined" && window.speechSynthesis) window.speechSynthesis.cancel();
// }

// type Recognizer = { start: () => void; stop: () => void } | null;

// export function createRecognizer(onResult: (text: string) => void, onEnd: () => void): Recognizer {
//   if (typeof window === "undefined") return null;
//   const W = window as unknown as { SpeechRecognition?: any; webkitSpeechRecognition?: any };
//   const SR = W.SpeechRecognition || W.webkitSpeechRecognition;
//   if (!SR) return null;

//   const rec = new SR();
//   rec.lang = "en-US";
//   rec.interimResults = false;
//   rec.maxAlternatives = 1;
//   rec.onresult = (e: any) => onResult(e.results[0][0].transcript as string);
//   rec.onerror = () => onEnd();
//   rec.onend = () => onEnd();
//   return rec;
// }
