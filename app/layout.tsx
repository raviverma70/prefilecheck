import type { Metadata } from "next";
import type { ReactNode } from "react";
import "./globals.css";

export const metadata: Metadata = {
  title: "PrefileCheck: form se pehle naam milao",
  description: "Aadhaar, marksheet aur bank me naam aur janm tithi ka farak dekho.",
};

export default function Layout({ children }: { children: ReactNode }) {
  return <html lang="hi-Latn"><body>{children}</body></html>;
}
