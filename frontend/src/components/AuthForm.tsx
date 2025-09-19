"use client";
import { useState } from "react";
import { useRouter } from "next/navigation";
import { z } from "zod";
import { api } from "@/src/lib/api";

type Props<T extends z.ZodTypeAny> = {
  title: string;
  submitText: string;
  schema: T;
  endpoint: "login" | "signup";
};

export default function AuthForm<T extends z.ZodTypeAny>({ title, submitText, schema, endpoint }: Props<T>) {
  const router = useRouter();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  const onSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const parsed = schema.safeParse({ email, password });
    if (!parsed.success) {
      setError(parsed.error.errors[0]?.message || "Invalid input");
      return;
    }
    setLoading(true); setError(null);
    try {
      await api.post(`/auth/${endpoint}`, { email, password });
      router.push("/");
    } catch (err: any) {
      setError(err?.response?.data?.message || "Something went wrong");
    } finally { setLoading(false); }
  };

  return (
    <form onSubmit={onSubmit} className="mx-auto mt-16 max-w-md space-y-4 rounded-2xl border p-6 bg-white">
      <h2 className="text-2xl font-semibold">{title}</h2>
      {error && <p className="text-sm text-red-600">{error}</p>}
      <div className="space-y-1">
        <label className="text-sm">Email</label>
        <input value={email} onChange={e=>setEmail(e.target.value)} type="email" className="w-full rounded-xl border p-3" placeholder="you@example.com"/>
      </div>
      <div className="space-y-1">
        <label className="text-sm">Password</label>
        <input value={password} onChange={e=>setPassword(e.target.value)} type="password" className="w-full rounded-xl border p-3" placeholder="••••••••"/>
      </div>
      <button disabled={loading} className="w-full rounded-xl bg-black py-3 text-white disabled:opacity-60">{loading ? "Please wait…" : submitText}</button>
    </form>
  );
}
