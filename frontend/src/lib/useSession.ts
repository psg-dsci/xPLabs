"use client";
import { useEffect, useState } from "react";
import { api } from "@/src/lib/api";

type Me = { id: number; email: string; created_at: string };
export function useSession() {
  const [me, setMe] = useState<Me | null>(null);
  const [loading, setLoading] = useState(true);
  useEffect(() => {
    let alive = true;
    api.get("/auth/me")
      .then(res => { if (alive) setMe(res.data); })
      .catch(() => { if (alive) setMe(null); })
      .finally(() => { if (alive) setLoading(false); });
    return () => { alive = false; };
  }, []);
  return { me, loading };
}
