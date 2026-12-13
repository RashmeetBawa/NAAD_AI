"use client";

import { useEffect, useRef, useState } from "react";
import { motion } from "framer-motion";
import { X } from "lucide-react";

export default function VideoPreview({ onClose }: { onClose: () => void }) {
  const ref = useRef<HTMLVideoElement>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let stream: MediaStream | null = null;
    navigator.mediaDevices
      ?.getUserMedia({ video: { facingMode: "user" }, audio: false })
      .then((s) => {
        stream = s;
        if (ref.current) ref.current.srcObject = s;
      })
      .catch(() => setError("Camera is blocked. Allow access in your browser settings."));

    return () => stream?.getTracks().forEach((t) => t.stop());
  }, []);

  return (
    <motion.div
      initial={{ opacity: 0, height: 0 }}
      animate={{ opacity: 1, height: "auto" }}
      exit={{ opacity: 0, height: 0 }}
      className="overflow-hidden px-4"
    >
      <div className="relative mb-2 overflow-hidden rounded-4xl bg-night shadow-lift ring-1 ring-white/10">
        {error ? (
          <p className="grid aspect-[4/3] max-h-[52vh] place-items-center p-8 text-center text-sm text-paper">{error}</p>
        ) : (
          <video
            ref={ref}
            autoPlay
            playsInline
            muted
            className="aspect-[3/4] max-h-[52vh] w-full scale-x-[-1] object-cover sm:aspect-[4/3]"
          />
        )}
        <button
          aria-label="Turn off camera"
          onClick={onClose}
          className="absolute right-3 top-3 rounded-full bg-black/45 p-2 text-white backdrop-blur-md"
        >
          <X size={15} />
        </button>
        <span className="absolute bottom-3 left-4 flex items-center gap-1.5 rounded-full bg-black/45 px-3 py-1 text-[10px] font-medium uppercase tracking-wider text-white backdrop-blur-md">
          <span className="h-1.5 w-1.5 rounded-full bg-moss-300" /> Camera on
        </span>
      </div>
    </motion.div>
  );
}
