// Messagerie de pickleballdujour.fr — Cloudflare Worker « pickleballdujour-inbox » + base D1 (binding DB).
// Un seul endroit pour les échanges LinkedIn (Linkup API), Messenger, Instagram et WhatsApp (API Meta),
// avec une fiche par personne et un agenda de rendez-vous (flux iCal pour Google Agenda et l'iPhone).
//
// Variables et secrets à définir dans Cloudflare (jamais dans ce dépôt public) :
//   ADMIN_HASH          facultatif : SHA-256 du code d'accès (sinon le code est vérifié auprès du worker des statistiques)
//   ICS_TOKEN           mot de passe du flux d'agenda (chaîne aléatoire)
//   LINKUP_KEY          clé API Linkup                        (secret)
//   LINKUP_LOGIN_TOKEN  jeton de connexion LinkedIn de Linkup  (secret)
//   META_VERIFY         jeton de vérification du webhook Meta  (facultatif, pour Messenger/Instagram/WhatsApp)
//   META_PAGE_TOKEN     jeton de la page Facebook              (secret, facultatif)
//   WA_TOKEN, WA_PHONE_ID  accès WhatsApp Cloud API            (secrets, facultatifs)
// Déclencheur programmé (cron) : toutes les 5 minutes, pour relever LinkedIn.

const ORIGINS = ["https://pickleballdujour.fr", "https://www.pickleballdujour.fr"];
const SCHEMA = [
  "CREATE TABLE IF NOT EXISTS ib_contacts (id INTEGER PRIMARY KEY AUTOINCREMENT, nom TEXT, canal TEXT, ext TEXT, url TEXT, avatar TEXT, ville TEXT, club TEXT, tel TEXT, email TEXT, notes TEXT, tags TEXT, cree INTEGER, maj INTEGER, UNIQUE(canal, ext))",
  "CREATE TABLE IF NOT EXISTS ib_convs (id TEXT PRIMARY KEY, canal TEXT, contact INTEGER, dernier INTEGER, apercu TEXT, non_lu INTEGER DEFAULT 0, statut TEXT DEFAULT 'ouvert')",
  "CREATE TABLE IF NOT EXISTS ib_msgs (id TEXT PRIMARY KEY, conv TEXT, sens TEXT, texte TEXT, ts INTEGER)",
  "CREATE INDEX IF NOT EXISTS ib_msgs_conv ON ib_msgs(conv, ts)",
  "CREATE TABLE IF NOT EXISTS ib_rdv (id INTEGER PRIMARY KEY AUTOINCREMENT, contact INTEGER, titre TEXT, debut INTEGER, duree INTEGER, lieu TEXT, notes TEXT, cree INTEGER)",
  "CREATE TABLE IF NOT EXISTS ib_meta (k TEXT PRIMARY KEY, v TEXT)",
];
let ready = false;
async function init(env) { if (ready) return; for (const s of SCHEMA) await env.DB.prepare(s).run(); ready = true; }

const sha = async (s) => [...new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s)))].map((b) => b.toString(16).padStart(2, "0")).join("");
const json = (o, h = {}, st = 200) => new Response(JSON.stringify(o), { status: st, headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store", ...h } });
const cors = (req) => { const o = req.headers.get("Origin") || ""; return ORIGINS.includes(o) ? { "Access-Control-Allow-Origin": o, "Access-Control-Allow-Methods": "GET,POST,OPTIONS", "Access-Control-Allow-Headers": "Content-Type", Vary: "Origin" } : {}; };
const now = () => Date.now();

// ---------- Fiches et conversations ----------
async function contact(env, canal, ext, nom, extra = {}) {
  const t = now();
  await env.DB.prepare("INSERT INTO ib_contacts (nom, canal, ext, url, avatar, cree, maj) VALUES (?,?,?,?,?,?,?) ON CONFLICT(canal, ext) DO UPDATE SET nom=COALESCE(NULLIF(excluded.nom,''), nom), url=COALESCE(excluded.url, url), avatar=COALESCE(excluded.avatar, avatar), maj=excluded.maj")
    .bind(nom || "", canal, String(ext), extra.url || null, extra.avatar || null, t, t).run();
  return (await env.DB.prepare("SELECT id FROM ib_contacts WHERE canal=? AND ext=?").bind(canal, String(ext)).first()).id;
}
async function message(env, { canal, conv, cid, mid, sens, texte, ts }) {
  const r = await env.DB.prepare("INSERT OR IGNORE INTO ib_msgs (id, conv, sens, texte, ts) VALUES (?,?,?,?,?)").bind(String(mid), conv, sens, texte || "", ts).run();
  const nouveau = r.meta && r.meta.changes > 0;
  await env.DB.prepare("INSERT INTO ib_convs (id, canal, contact, dernier, apercu, non_lu) VALUES (?,?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET dernier=MAX(dernier, excluded.dernier), apercu=CASE WHEN excluded.dernier>=dernier THEN excluded.apercu ELSE apercu END, non_lu=non_lu+excluded.non_lu, contact=excluded.contact")
    .bind(conv, canal, cid, ts, (texte || "").slice(0, 140), nouveau && sens === "in" ? 1 : 0).run();
  return nouveau;
}

// ---------- LinkedIn via Linkup API ----------
const LK = "https://api.linkupapi.com/v1";
async function linkup(env, path, body) {
  const r = await fetch(LK + path, { method: "POST", headers: { "Content-Type": "application/json", "x-api-key": env.LINKUP_KEY }, body: JSON.stringify({ login_token: env.LINKUP_LOGIN_TOKEN, country: "FR", ...body }) });
  const t = await r.text(); let j; try { j = JSON.parse(t); } catch (e) { j = { raw: t.slice(0, 500) }; }
  if (!r.ok) throw new Error("Linkup " + r.status + " " + JSON.stringify(j).slice(0, 300));
  return j;
}
const pick = (o, ...ks) => { for (const k of ks) { const v = k.split(".").reduce((a, x) => (a == null ? a : a[x]), o); if (v != null && v !== "") return v; } return null; };
const arr = (j) => pick(j, "data.conversations", "data.messages", "data.results", "data", "conversations", "messages", "results") || [];
const tsOf = (v) => { if (!v) return now(); if (typeof v === "number") return v < 1e12 ? v * 1000 : v; const d = Date.parse(v); return isNaN(d) ? now() : d; };

async function syncLinkedIn(env) {
  if (!env.LINKUP_KEY || !env.LINKUP_LOGIN_TOKEN) return { skip: "linkup non configuré" };
  const inbox = await linkup(env, "/messages/inbox", { total_results: 20 });
  const convs = arr(inbox); let n = 0;
  await env.DB.prepare("INSERT OR REPLACE INTO ib_meta (k, v) VALUES ('linkup_last', ?)").bind(JSON.stringify(inbox).slice(0, 4000)).run();
  for (const c of (Array.isArray(convs) ? convs : [])) {
    const convId = pick(c, "conversation_id", "id", "conversationId", "thread_id"); if (!convId) continue;
    const who = pick(c, "participant", "participants.0", "interlocutor", "recipient", "sender") || c;
    const nom = pick(who, "name", "full_name", "fullName") || [pick(who, "first_name", "firstName"), pick(who, "last_name", "lastName")].filter(Boolean).join(" ") || pick(c, "name", "title") || "Contact LinkedIn";
    const url = pick(who, "linkedin_url", "profile_url", "url", "public_profile_url");
    const ext = url || pick(who, "id", "urn", "public_id") || convId;
    const cid = await contact(env, "linkedin", ext, nom, { url, avatar: pick(who, "profile_picture", "picture", "avatar") });
    const last = pick(c, "last_message_date", "last_activity_at", "updated_at", "timestamp", "date");
    const known = await env.DB.prepare("SELECT dernier FROM ib_convs WHERE id=?").bind("li:" + convId).first();
    if (known && last && tsOf(last) <= known.dernier) continue;
    const conv = await linkup(env, "/messages/conversation", { conversation_id: convId, total_results: 20 });
    for (const m of arr(conv)) {
      const texte = pick(m, "text", "message", "body", "content", "message_text") || "";
      const mine = !!pick(m, "is_me", "from_me", "is_sender", "isMe") || /me|self|moi/i.test(String(pick(m, "sender_type") || ""));
      const mid = pick(m, "id", "message_id", "urn") || (convId + ":" + tsOf(pick(m, "date", "timestamp", "created_at")) + ":" + texte.slice(0, 20));
      if (await message(env, { canal: "linkedin", conv: "li:" + convId, cid, mid: "li:" + mid, sens: mine ? "out" : "in", texte, ts: tsOf(pick(m, "date", "timestamp", "created_at", "sent_at")) })) n++;
    }
  }
  return { conversations: convs.length || 0, nouveaux: n };
}

// ---------- Meta : Messenger, Instagram, WhatsApp (webhook) ----------
async function metaWebhook(env, body) {
  if (body.object === "whatsapp_business_account") {
    for (const e of body.entry || []) for (const ch of e.changes || []) {
      const v = ch.value || {}; const names = Object.fromEntries((v.contacts || []).map((c) => [c.wa_id, c.profile && c.profile.name]));
      for (const m of v.messages || []) {
        const cid = await contact(env, "whatsapp", m.from, names[m.from] || "+" + m.from);
        await env.DB.prepare("UPDATE ib_contacts SET tel=COALESCE(tel, ?) WHERE id=?").bind("+" + m.from, cid).run();
        await message(env, { canal: "whatsapp", conv: "wa:" + m.from, cid, mid: "wa:" + m.id, sens: "in", texte: (m.text && m.text.body) || "[" + m.type + "]", ts: tsOf(+m.timestamp) });
      }
    }
    return;
  }
  const canal = body.object === "instagram" ? "instagram" : "messenger";
  for (const e of body.entry || []) for (const ev of e.messaging || []) {
    if (!ev.message) continue; const out = !!ev.message.is_echo; const other = out ? ev.recipient.id : ev.sender.id;
    let nom = ""; if (env.META_PAGE_TOKEN) { try { const p = await (await fetch(`https://graph.facebook.com/v21.0/${other}?fields=name,username&access_token=${env.META_PAGE_TOKEN}`)).json(); nom = p.name || p.username || ""; } catch (x) {} }
    const cid = await contact(env, canal, other, nom || "Contact " + canal);
    await message(env, { canal, conv: canal.slice(0, 2) + ":" + other, cid, mid: canal.slice(0, 2) + ":" + ev.message.mid, sens: out ? "out" : "in", texte: ev.message.text || "[pièce jointe]", ts: ev.timestamp || now() });
  }
}

// ---------- Envoi ----------
async function send(env, convId, texte) {
  const c = await env.DB.prepare("SELECT c.*, k.url, k.ext FROM ib_convs c JOIN ib_contacts k ON k.id=c.contact WHERE c.id=?").bind(convId).first();
  if (!c) throw new Error("conversation inconnue");
  if (c.canal === "linkedin") {
    if (!c.url) throw new Error("profil LinkedIn inconnu pour cette personne");
    await linkup(env, "/messages/send-message", { linkedin_url: c.url, message_text: texte });
  } else if (c.canal === "whatsapp") {
    const r = await fetch(`https://graph.facebook.com/v21.0/${env.WA_PHONE_ID}/messages`, { method: "POST", headers: { Authorization: "Bearer " + env.WA_TOKEN, "Content-Type": "application/json" }, body: JSON.stringify({ messaging_product: "whatsapp", to: c.ext, type: "text", text: { body: texte } }) });
    if (!r.ok) throw new Error("WhatsApp " + r.status + " " + (await r.text()).slice(0, 200));
  } else {
    const r = await fetch(`https://graph.facebook.com/v21.0/me/messages?access_token=${env.META_PAGE_TOKEN}`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ recipient: { id: c.ext }, messaging_type: "RESPONSE", message: { text: texte } }) });
    if (!r.ok) throw new Error("Meta " + r.status + " " + (await r.text()).slice(0, 200));
  }
  await message(env, { canal: c.canal, conv: convId, cid: c.contact, mid: convId + ":out:" + now(), sens: "out", texte, ts: now() });
}

// ---------- Agenda (flux iCal) ----------
const icsEsc = (s) => String(s || "").replace(/\\/g, "\\\\").replace(/;/g, "\\;").replace(/,/g, "\\,").replace(/\n/g, "\\n");
const icsDate = (ms) => new Date(ms).toISOString().replace(/[-:]/g, "").replace(/\.\d{3}/, "");
async function ics(env) {
  const r = await env.DB.prepare("SELECT r.*, k.nom, k.canal, k.tel FROM ib_rdv r LEFT JOIN ib_contacts k ON k.id=r.contact WHERE r.debut > ? ORDER BY r.debut").bind(now() - 90 * 864e5).all();
  const L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Pickleball du Jour//Messagerie//FR", "X-WR-CALNAME:Pickleball du Jour – rendez-vous", "CALSCALE:GREGORIAN", "METHOD:PUBLISH"];
  for (const e of r.results) L.push("BEGIN:VEVENT", "UID:rdv-" + e.id + "@pickleballdujour.fr", "DTSTAMP:" + icsDate(e.cree), "DTSTART:" + icsDate(e.debut), "DTEND:" + icsDate(e.debut + (e.duree || 60) * 60000), "SUMMARY:" + icsEsc(e.titre || "Rendez-vous " + (e.nom || "")), "LOCATION:" + icsEsc(e.lieu), "DESCRIPTION:" + icsEsc([e.nom && "Avec " + e.nom + " (" + e.canal + ")", e.tel, e.notes].filter(Boolean).join("\n")), "END:VEVENT");
  L.push("END:VCALENDAR");
  return new Response(L.join("\r\n"), { headers: { "Content-Type": "text/calendar; charset=utf-8", "Cache-Control": "no-store" } });
}

// ---------- Accès : le même code que la console (vérifié par le worker des statistiques) ----------
const okCodes = new Map();
async function admin(env, k) {
  const hk = await sha(k);
  if (env.ADMIN_HASH) return hk === env.ADMIN_HASH;
  const c = okCodes.get(hk); if (c && c > now()) return true;
  const r = await (env.STATS ? env.STATS : globalThis).fetch("https://pickleballdujour-stats.thierry-garot-17.workers.dev/nlvilles?k=" + encodeURIComponent(k));
  if (r.ok) { okCodes.set(hk, now() + 6 * 3600e3); return true; }
  return false;
}

// ---------- Routeur ----------
export default {
  async fetch(req, env) {
    const url = new URL(req.url); const h = cors(req);
    if (req.method === "OPTIONS") return new Response(null, { headers: h });
    await init(env);
    const p = url.pathname;
    if (p === "/agenda.ics") return url.searchParams.get("t") === env.ICS_TOKEN && env.ICS_TOKEN ? ics(env) : new Response("non", { status: 403 });
    if (p === "/meta") {
      if (req.method === "GET") return url.searchParams.get("hub.verify_token") === env.META_VERIFY && env.META_VERIFY ? new Response(url.searchParams.get("hub.challenge")) : new Response("non", { status: 403 });
      try { await metaWebhook(env, await req.json()); } catch (e) {} return new Response("ok");
    }
    const k = url.searchParams.get("k") || "";
    if (!k || !(await admin(env, k))) return json({ error: "code" }, h, 401);
    try {
      if (p === "/inbox") {
        const c = await env.DB.prepare("SELECT c.*, k.nom, k.avatar, k.club, k.ville FROM ib_convs c JOIN ib_contacts k ON k.id=c.contact ORDER BY c.dernier DESC LIMIT 300").all();
        const cfg = { linkedin: !!(env.LINKUP_KEY && env.LINKUP_LOGIN_TOKEN), meta: !!env.META_PAGE_TOKEN, whatsapp: !!(env.WA_TOKEN && env.WA_PHONE_ID), ics: env.ICS_TOKEN ? url.origin + "/agenda.ics?t=" + env.ICS_TOKEN : null };
        return json({ convs: c.results, cfg }, h);
      }
      if (p === "/conv") {
        const id = url.searchParams.get("id");
        const m = await env.DB.prepare("SELECT * FROM ib_msgs WHERE conv=? ORDER BY ts").bind(id).all();
        const c = await env.DB.prepare("SELECT k.* FROM ib_convs c JOIN ib_contacts k ON k.id=c.contact WHERE c.id=?").bind(id).first();
        const r = c ? await env.DB.prepare("SELECT * FROM ib_rdv WHERE contact=? ORDER BY debut DESC").bind(c.id).all() : { results: [] };
        await env.DB.prepare("UPDATE ib_convs SET non_lu=0 WHERE id=?").bind(id).run();
        return json({ msgs: m.results, contact: c, rdv: r.results }, h);
      }
      if (req.method !== "POST") return json({ error: "méthode" }, h, 405);
      const b = await req.json();
      if (p === "/send") { await send(env, b.conv, String(b.texte || "").slice(0, 3000)); return json({ ok: 1 }, h); }
      if (p === "/contact") {
        const f = ["nom", "ville", "club", "tel", "email", "notes", "tags"].filter((x) => x in b);
        if (f.length) await env.DB.prepare(`UPDATE ib_contacts SET ${f.map((x) => x + "=?").join(",")}, maj=? WHERE id=?`).bind(...f.map((x) => String(b[x] || "").slice(0, 2000)), now(), b.id).run();
        return json({ ok: 1 }, h);
      }
      if (p === "/statut") { await env.DB.prepare("UPDATE ib_convs SET statut=? WHERE id=?").bind(b.statut === "archive" ? "archive" : "ouvert", b.conv).run(); return json({ ok: 1 }, h); }
      if (p === "/rdv") {
        if (b.supprimer) await env.DB.prepare("DELETE FROM ib_rdv WHERE id=?").bind(b.supprimer).run();
        else await env.DB.prepare("INSERT INTO ib_rdv (contact, titre, debut, duree, lieu, notes, cree) VALUES (?,?,?,?,?,?,?)").bind(b.contact || null, String(b.titre || "").slice(0, 200), +b.debut, +b.duree || 60, String(b.lieu || "").slice(0, 200), String(b.notes || "").slice(0, 1000), now()).run();
        return json({ ok: 1 }, h);
      }
      if (p === "/sync") return json(await syncLinkedIn(env), h);
      return json({ error: "inconnu" }, h, 404);
    } catch (e) { return json({ error: String(e.message || e).slice(0, 400) }, h, 500); }
  },
  async scheduled(ev, env, ctx) { await init(env); ctx.waitUntil(syncLinkedIn(env).catch(() => {})); },
};
