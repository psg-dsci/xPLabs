"use client";
import Link from "next/link";
import { useSession } from "@/src/lib/useSession";

export default function Landing() {
  const { me, loading } = useSession();
  return (
    <section className="flex flex-col items-center gap-6 text-center py-20">
      <h1 className="text-4xl font-bold">Level up with 7‑day Python</h1>
      <p className="text-gray-600 max-w-xl">Bite‑sized lessons, daily nudges, XP & streaks. Start free, upgrade anytime.</p>
      {loading ? null : me ? (
        <div className="rounded-xl border px-4 py-2">Signed in as <span className="font-medium">{me.email}</span></div>
      ) : (
        <div className="flex gap-4">
          <Link href="/auth/signup" className="rounded-2xl px-5 py-3 bg-black text-white">Get started</Link>
          <Link href="/auth/login" className="rounded-2xl px-5 py-3 border">I already have an account</Link>
        </div>
      )}
    </section>
  );
}
