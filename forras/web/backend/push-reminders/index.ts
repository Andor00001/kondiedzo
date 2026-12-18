// Edzésnapi emlékeztetők. GET: nyilvános kulcs az értesítésekhez. POST (óránként, belső időzítőből): kiküldés.
import "jsr:@supabase/functions-js/edge-runtime.d.ts";
import { createClient } from "jsr:@supabase/supabase-js@2";
import webpush from "npm:web-push@3.6.7";

const ALLOWED = ["https://kondiedzo.hu", "https://www.kondiedzo.hu", "http://kondiedzo.hu", "http://localhost:8765"];
function cors(req: Request) {
  const o = req.headers.get("origin") ?? "";
  return { "Access-Control-Allow-Origin": ALLOWED.includes(o) ? o : ALLOWED[0], "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type", "Access-Control-Allow-Methods": "GET, POST, OPTIONS", "Vary": "Origin" };
}
function json(req: Request, body: unknown, status = 200) {
  return new Response(JSON.stringify(body), { status, headers: { ...cors(req), "Content-Type": "application/json" } });
}
const admin = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, { auth: { persistSession: false } });

async function keys() {
  const { data } = await admin.from("app_secrets").select("k,v").in("k", ["vapid_pub", "vapid_priv"]);
  const m: Record<string, string> = {}; (data ?? []).forEach((r) => (m[r.k] = r.v));
  if (m.vapid_pub && m.vapid_priv) return m;
  const k = webpush.generateVAPIDKeys();
  await admin.from("app_secrets").upsert([{ k: "vapid_pub", v: k.publicKey }, { k: "vapid_priv", v: k.privateKey }], { onConflict: "k", ignoreDuplicates: true });
  const again = await admin.from("app_secrets").select("k,v").in("k", ["vapid_pub", "vapid_priv"]);
  (again.data ?? []).forEach((r) => (m[r.k] = r.v));
  return m;
}
function budapest() {
  const p = new Intl.DateTimeFormat("en-CA", { timeZone: "Europe/Budapest", year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", hour12: false, weekday: "short" }).formatToParts(new Date());
  const g = (t: string) => p.find((x) => x.type === t)?.value ?? "";
  const wd = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"].indexOf(g("weekday")) + 1;
  return { date: `${g("year")}-${g("month")}-${g("day")}`, hour: Number(g("hour")) % 24, wd };
}
const TEXTS = ["Ma edzésnap van. A gépek várnak, a terv kész.", "Mai edzés: nyisd meg, és már indulhat is az első sorozat.", "Ma edzés van betervezve. Rövid idő is számít."];

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors(req) });
  try {
    if (req.method === "GET") { const k = await keys(); return json(req, { key: k.vapid_pub }); }
    const cron = req.headers.get("x-cron") ?? "";
    const { data: s } = await admin.from("app_secrets").select("v").eq("k", "cron").maybeSingle();
    if (!s || !cron || cron !== s.v) return json(req, { error: "auth" }, 401);
    const k = await keys();
    webpush.setVapidDetails("mailto:info@ori.hu", k.vapid_pub, k.vapid_priv);
    const now = budapest();
    const { data: subs } = await admin.from("push_subs").select("id,endpoint,p256dh,auth,days,hour,last_sent").eq("enabled", true).contains("days", [now.wd]).lte("hour", now.hour);
    let sent = 0, gone = 0;
    for (const x of subs ?? []) {
      if (x.last_sent === now.date) continue;
      const body = JSON.stringify({ title: "Kondiedző", body: TEXTS[(now.wd + x.id) % TEXTS.length], url: "/#edzes" });
      try {
        await webpush.sendNotification({ endpoint: x.endpoint, keys: { p256dh: x.p256dh, auth: x.auth } }, body, { TTL: 6 * 3600 });
        sent++; await admin.from("push_subs").update({ last_sent: now.date }).eq("id", x.id);
      } catch (e) {
        const code = (e as { statusCode?: number }).statusCode;
        if (code === 404 || code === 410) { gone++; await admin.from("push_subs").delete().eq("id", x.id); }
      }
    }
    return json(req, { ok: true, sent, gone, at: now });
  } catch (e) {
    return json(req, { error: String(e) }, 500);
  }
});
