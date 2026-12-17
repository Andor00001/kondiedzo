// Terem ellenőrzése: a belépett e-mail-cím a terem honlapjához tartozik-e.
import "jsr:@supabase/functions-js/edge-runtime.d.ts";
import { createClient } from "jsr:@supabase/supabase-js@2";

const ALLOWED = ["https://kondiedzo.hu", "https://www.kondiedzo.hu", "http://kondiedzo.hu", "http://localhost:8765"];
const FREE = new Set(["gmail.com", "googlemail.com", "freemail.hu", "citromail.hu", "yahoo.com", "yahoo.hu", "outlook.com", "outlook.hu", "hotmail.com", "hotmail.hu", "live.com",
  "icloud.com", "me.com", "t-online.hu", "indamail.hu", "vipmail.hu", "mailbox.hu", "proton.me", "protonmail.com", "upcmail.hu", "digikabel.hu", "invitel.hu", "t-email.hu", "gmx.com", "gmx.net"]);

function cors(req: Request) {
  const o = req.headers.get("origin") ?? "";
  return { "Access-Control-Allow-Origin": ALLOWED.includes(o) ? o : ALLOWED[0], "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type", "Access-Control-Allow-Methods": "POST, OPTIONS", "Vary": "Origin" };
}
function json(req: Request, body: unknown, status = 200) {
  return new Response(JSON.stringify(body), { status, headers: { ...cors(req), "Content-Type": "application/json" } });
}
function siteUrl(raw: string): URL | null {
  try {
    const u = new URL(/^https?:\/\//i.test(raw.trim()) ? raw.trim() : "https://" + raw.trim());
    const h = u.hostname.toLowerCase();
    if (!h.includes(".") || /^[\d.]+$/.test(h) || h.includes(":") || h === "localhost" || h.endsWith(".local") || h.endsWith(".internal")) return null;
    return u;
  } catch { return null; }
}
function base(host: string) { const p = host.replace(/^www\./, "").split("."); return p.slice(-2).join("."); }
async function page(url: string): Promise<string> {
  try {
    const r = await fetch(url, { redirect: "follow", signal: AbortSignal.timeout(6000), headers: { "User-Agent": "KondiedzoEllenorzo/1.0 (+https://kondiedzo.hu)" } });
    if (!r.ok || !(r.headers.get("content-type") ?? "").includes("text")) return "";
    return (await r.text()).slice(0, 400000);
  } catch { return ""; }
}
function clean(t: string) {
  return t.toLowerCase().replace(/&#64;|&#x40;|&commat;/g, "@").replace(/\s*(\[|\()\s*(at|kukac)\s*(\]|\))\s*/g, "@").replace(/\s*(\[|\()\s*(dot|pont)\s*(\]|\))\s*/g, ".");
}

Deno.serve(async (req: Request) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors(req) });
  if (req.method !== "POST") return json(req, { error: "method" }, 405);
  const token = (req.headers.get("Authorization") ?? "").replace(/^Bearer\s+/i, "");
  const url = Deno.env.get("SUPABASE_URL")!;
  const admin = createClient(url, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, { auth: { persistSession: false, autoRefreshToken: false } });
  if (!token) return json(req, { error: "auth" }, 401);
  const { data: u } = await admin.auth.getUser(token);
  if (!u?.user?.email) return json(req, { error: "auth" }, 401);
  let gymId = "";
  try { gymId = String((await req.json()).gym_id ?? ""); } catch { /* üres */ }
  if (!/^[0-9a-f-]{36}$/i.test(gymId)) return json(req, { error: "gym_id" }, 400);

  const { data: gym } = await admin.from("gyms").select("id, owner, name, website, status").eq("id", gymId).maybeSingle();
  if (!gym || gym.owner !== u.user.id) return json(req, { error: "not_found" }, 404);
  if (gym.status !== "pending") return json(req, { status: gym.status });

  const email = u.user.email.toLowerCase(), dom = email.split("@")[1] ?? "";
  const site = siteUrl(gym.website);
  let ok = false, note = "";
  if (!site) note = "A megadott honlapcím nem használható. Kézi jóváhagyásra vár.";
  else {
    const root = site.origin;
    const texts = await Promise.all([site.href, root + "/kapcsolat", root + "/elerhetoseg", root + "/elerhetosegek", root + "/contact", root + "/impresszum"].map(page));
    const all = clean(texts.join(" "));
    if (!all) note = "A terem honlapját nem értük el. Kézi jóváhagyásra vár.";
    else {
      const sb = base(site.hostname.toLowerCase());
      const domainMatch = !FREE.has(dom) && (dom === sb || dom.endsWith("." + sb));
      const onSite = all.includes(email);
      const words = gym.name.toLowerCase().split(/[^a-z0-9áéíóöőúüű]+/).filter((w: string) => w.length >= 4);
      const hits = words.filter((w: string) => all.includes(w)).length;
      const nameOk = words.length === 0 ? false : hits >= Math.ceil(words.length / 2);
      if ((domainMatch || onSite) && nameOk) { ok = true; note = onSite ? "A belépéshez használt e-mail-cím szerepel a terem honlapján." : "A belépéshez használt e-mail-cím a terem honlapjának címéről való."; }
      else if (!nameOk) note = "A terem neve nem található a megadott honlapon. Kézi jóváhagyásra vár.";
      else note = "Az e-mail-cím nem a honlap címéről való, és a honlapon sem szerepel. Kézi jóváhagyásra vár.";
    }
  }
  const patch = ok ? { status: "approved", auto_ok: true, check_note: note } : { check_note: note };
  await admin.from("gyms").update(patch).eq("id", gymId);
  return json(req, { status: ok ? "approved" : "pending", note });
});
