import type { Metadata, Viewport } from "next";
import { AppProvider } from "@/lib/store";
import Atmosphere from "@/components/Atmosphere";
import "./globals.css";

export const metadata: Metadata = {
  title: "NAAD AI",
  description: "Listening. Understanding. Growing with you.",
};

export const viewport: Viewport = { themeColor: "#F6F1E7" };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" suppressHydrationWarning>
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="" />
        <link
          href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght,SOFT@9..144,400..600,50&family=Inter:wght@400;500;600&display=swap"
          rel="stylesheet"
        />
      </head>
      <body className="grain" suppressHydrationWarning>
        <Atmosphere />
        <AppProvider>{children}</AppProvider>
      </body>
    </html>
  );
}
