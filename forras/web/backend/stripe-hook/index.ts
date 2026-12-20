// Kondiedző – a Stripe visszaigazolásait fogadja, és beírja az előfizetés állapotát.
// Beállítás: a STRIPE_WEBHOOK_SECRET titok (a Stripe-ban a visszaigazoló cím "Signing secret" értéke).
// A "Verify JWT" kapcsoló legyen KI: a Stripe nem küld belépési jegyet, az aláírását ellenőrizzük.
import "jsr:@supabase/functions-js/edge-runtime.d.ts";

const enc = new TextEncoder();

function same(a: string, b: string): boolean {
  if (a.length !== b.length) return false;
  let d = 0;
  for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return d === 0;
}

async function signed(body: string, header: string, secret: string): Promise<boolean> {
  let t = "";
  const sigs: string[] = [];
  for (const part of header.split(",")) {
    const i = part.indexOf("=");
    if (i < 0) continue;
    const k = part.slice(0, i).trim(), v = part.slice(i + 1).trim();
    if (k === "t") t = v; else if (k === "v1") sigs.push(v);
  }
  if (!t || !sigs.length) return false;
  if (Math.abs(Date.now() / 1000 - Number(t)) > 300) return false;
  const key = await crypto.subtle.importKey("raw", enc.encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const mac = new Uint8Array(await crypto.subtle.sign("HMAC", key, enc.encode(t + "." + body)));
  const hex = Array.from(mac).map((b) => b.toString(16).padStart(2, "0")).join("");
  return sigs.some((s) => same(s, hex));
}

async function save(p: Record<string, unknown>): Promise<boolean> {
  const url = Deno.env.get("SUPABASE_URL"), key = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY");
  if (!url || !key) return false;
  const r = await fetch(url + "/rest/v1/rpc/sub_upsert", {
    method: "POST",
    headers: { "Content-Type": "application/json", apikey: key, Authorization: "Bearer " + key },
    body: JSON.stringify({ p }),
  });
  if (!r.ok) console.error("sub_upsert", r.status, await r.text());
  return r.ok;
}

Deno.serve(async (req: Request) => {
  if (req.method !== "POST") return new Response("ok");
  const secret = Deno.env.get("STRIPE_WEBHOOK_SECRET");
  if (!secret) return new Response("nincs beallitva", { status: 503 });
  const body = await req.text();
  if (!(await signed(body, req.headers.get("stripe-signature") ?? "", secret))) return new Response("rossz alairas", { status: 400 });

  // deno-lint-ignore no-explicit-any
  let ev: any;
  try { ev = JSON.parse(body); } catch { return new Response("rossz adat", { status: 400 }); }
  const o = ev?.data?.object ?? {}, type = String(ev?.type ?? "");
  // a Stripe-fiókban más oldalak fizetései is futnak: csak a Kondiedző jelölésűekkel foglalkozunk
  if (o?.metadata?.app !== "kondiedzo") return Response.json({ received: true, skipped: true });

  let p: Record<string, unknown> | null = null;
  if (type === "checkout.session.completed" && o.mode === "subscription" && o.subscription) {
    p = {
      stripe_sub: String(o.subscription),
      user_id: o.client_reference_id ?? "",
      customer: o.customer ?? "",
      email: o.customer_details?.email ?? o.customer_email ?? "",
    };
  } else if (type.startsWith("customer.subscription.")) {
    const it = o.items?.data?.[0], rec = it?.price?.recurring;
    const end = o.current_period_end ?? it?.current_period_end ?? null;
    p = {
      stripe_sub: String(o.id),
      customer: o.customer ?? "",
      status: type.endsWith(".deleted") ? "canceled" : String(o.status ?? ""),
      cancel: !!o.cancel_at_period_end || !!o.cancel_at,
      period_end: end ? new Date(Number(end) * 1000).toISOString() : null,
      plan: rec ? (rec.interval === "month" && Number(rec.interval_count) === 6 ? "felev" : "havi") : "",
      ev: Number(ev.created ?? 0),
    };
  }
  if (p && !(await save(p))) return new Response("mentes sikertelen", { status: 500 });
  return Response.json({ received: true });
});
