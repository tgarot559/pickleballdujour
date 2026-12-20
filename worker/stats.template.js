// Statistiques de pickleballdujour.fr — Cloudflare Worker + base D1 (binding DB).
// Aucune adresse IP ni cookie stocké : un identifiant de visiteur quotidien est dérivé
// d'un hachage (IP + navigateur + date), non réversible, renouvelé chaque jour.
// À coller dans le Worker « pickleballdujour-stats ». Remplacer ADMIN_HASH par le SHA-256 du code d'accès.
const ADMIN_HASH = "__ADMIN_HASH__";
const MAILQ_HASH = "__MAILQ_HASH__"; // clé de la tâche programmée qui envoie les e-mails de confirmation depuis Gmail
const ORIGINS = ["https://pickleballdujour.fr", "https://www.pickleballdujour.fr"];

const EDITO_TABLE = "CREATE TABLE IF NOT EXISTS edito (id TEXT PRIMARY KEY, statut TEXT, data TEXT, ts INTEGER)";
const SCHEMA = [
  "CREATE TABLE IF NOT EXISTS avis (id INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER, nom TEXT, ville TEXT, niveau TEXT, note INTEGER, texte TEXT, statut TEXT, vid TEXT, page TEXT)",
  "CREATE INDEX IF NOT EXISTS avis_statut ON avis(statut)",
  "CREATE TABLE IF NOT EXISTS hits (ts INTEGER, day TEXT, path TEXT, lang TEXT, ref TEXT, ref_host TEXT, src TEXT, utm TEXT, country TEXT, city TEXT, device TEXT, vid TEXT, ev TEXT, ev_val TEXT)",
  "CREATE INDEX IF NOT EXISTS hits_day ON hits(day)",
  "CREATE TABLE IF NOT EXISTS push_subs (endpoint TEXT PRIMARY KEY, ts INTEGER, lang TEXT)",
  "CREATE TABLE IF NOT EXISTS meta (k TEXT PRIMARY KEY, v TEXT)",
  "CREATE TABLE IF NOT EXISTS profs (id INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER, nom TEXT, type TEXT, ville TEXT, cp TEXT, dept TEXT, la REAL, lo REAL, url TEXT, email TEXT, niveaux TEXT, diplome TEXT, texte TEXT, statut TEXT, vid TEXT, maj TEXT)",
  "CREATE TABLE IF NOT EXISTS alertes_tournois (id INTEGER PRIMARY KEY AUTOINCREMENT, tournoi_id TEXT NOT NULL, tournoi_nom TEXT NOT NULL, tournoi_debut TEXT NOT NULL, email TEXT NOT NULL, type_alerte TEXT NOT NULL DEFAULT 'les-deux', token TEXT NOT NULL UNIQUE, created_at INTEGER NOT NULL, sent_ouverture INTEGER, sent_rappel_j7 INTEGER, sent_rappel_j2 INTEGER, statut TEXT NOT NULL DEFAULT 'actif')",
  "CREATE UNIQUE INDEX IF NOT EXISTS idx_alertes_uniq ON alertes_tournois (tournoi_id, email, type_alerte)",
  "CREATE INDEX IF NOT EXISTS idx_alertes_email ON alertes_tournois (email)",
  "CREATE INDEX IF NOT EXISTS idx_alertes_tournoi ON alertes_tournois (tournoi_id)",
];

// ---------- Notifications (Web Push sans contenu : le téléphone va chercher le conseil du jour) ----------
const VAPID_PUBLIC = "BAvVVsT0goxYtefwBLiCWDmNAXtPdmNKLj8IEi0DQSyJ2_miJbCINtOwXgXoSr_-kzuo5Q_jHNI0x1qW3XhHEBA";
const b64u = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const b64uStr = (s) => b64u(new TextEncoder().encode(s));
let _key = null;
async function vapidKey(env) {
  if (!_key) _key = await crypto.subtle.importKey("jwk", JSON.parse(env.VAPID_JWK), { name: "ECDSA", namedCurve: "P-256" }, false, ["sign"]);
  return _key;
}
async function vapidJWT(env, aud) {
  const head = b64uStr(JSON.stringify({ typ: "JWT", alg: "ES256" }));
  const body = b64uStr(JSON.stringify({ aud, exp: Math.floor(Date.now() / 1000) + 12 * 3600, sub: "mailto:contact@pickleballdujour.fr" }));
  const sig = await crypto.subtle.sign({ name: "ECDSA", hash: "SHA-256" }, await vapidKey(env), new TextEncoder().encode(head + "." + body));
  return head + "." + body + "." + b64u(sig);
}
async function pushOne(env, endpoint) {
  const aud = new URL(endpoint).origin;
  const r = await fetch(endpoint, { method: "POST", headers: { Authorization: `vapid t=${await vapidJWT(env, aud)}, k=${VAPID_PUBLIC}`, TTL: "43200", Urgency: "normal", "Content-Length": "0" } });
  if (r.status === 404 || r.status === 410) await env.DB.prepare("DELETE FROM push_subs WHERE endpoint=?").bind(endpoint).run();
  return r.status;
}
async function pushAll(env) {
  const subs = (await env.DB.prepare("SELECT endpoint FROM push_subs").all()).results;
  const res = { total: subs.length, ok: 0, gone: 0, err: 0 };
  for (let i = 0; i < subs.length; i += 40) {
    const st = await Promise.all(subs.slice(i, i + 40).map((x) => pushOne(env, x.endpoint).catch(() => 0)));
    for (const c of st) c >= 200 && c < 300 ? res.ok++ : c === 404 || c === 410 ? res.gone++ : res.err++;
  }
  return res;
}
async function dailyPush(env) {
  const today = new Intl.DateTimeFormat("en-CA", { timeZone: "Europe/Paris" }).format(new Date());
  const last = (await env.DB.prepare("SELECT v FROM meta WHERE k='push_last'").all()).results[0];
  if (last && last.v === today) return { skip: "deja envoye" };
  const tip = await fetch("https://pickleballdujour.fr/tip-du-jour.json", { cf: { cacheTtl: 0 } }).then((r) => r.json()).catch(() => null);
  if (!tip || tip.date !== today) return { skip: "pas de nouveau conseil" };
  const res = await pushAll(env);
  await env.DB.prepare("INSERT OR REPLACE INTO meta (k, v) VALUES ('push_last', ?)").bind(today).run();
  return res;
}

function cors(req) {
  const o = req.headers.get("Origin") || "";
  return { "Access-Control-Allow-Origin": ORIGINS.includes(o) ? o : ORIGINS[0], "Access-Control-Allow-Methods": "GET,POST,OPTIONS", "Access-Control-Allow-Headers": "Content-Type", "Vary": "Origin" };
}
const json = (d, h, s = 200) => new Response(JSON.stringify(d), { status: s, headers: { "Content-Type": "application/json", ...h } });

async function sha(s) {
  const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s));
  return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, "0")).join("");
}

function classify(host) {
  if (!host) return "Direct";
  const h = host.replace(/^www\./, "");
  if (h.endsWith("pickleballdujour.fr") || h.endsWith("pickleballdujour.com")) return "Interne";
  const map = [
    [/chatgpt\.com|openai\.com/, "IA · ChatGPT"], [/perplexity\.ai/, "IA · Perplexity"], [/claude\.ai/, "IA · Claude"],
    [/gemini\.google|bard\.google/, "IA · Gemini"], [/copilot\.microsoft|bing\.com\/chat/, "IA · Copilot"], [/mistral\.ai|chat\.mistral/, "IA · Le Chat"],
    [/google\./, "Recherche · Google"], [/bing\.com/, "Recherche · Bing"], [/duckduckgo/, "Recherche · DuckDuckGo"], [/qwant/, "Recherche · Qwant"], [/ecosia/, "Recherche · Ecosia"], [/yahoo/, "Recherche · Yahoo"],
    [/facebook\.com|fb\.com|m\.facebook/, "Réseau · Facebook"], [/instagram/, "Réseau · Instagram"], [/linkedin|lnkd\.in/, "Réseau · LinkedIn"], [/t\.co$|twitter|x\.com/, "Réseau · X"], [/tiktok/, "Réseau · TikTok"], [/youtube|youtu\.be/, "Réseau · YouTube"], [/whatsapp/, "Messagerie · WhatsApp"],
    [/mail\.google|outlook|brevo|sendibt|mailchi|kit\.com/, "E-mail"],
  ];
  for (const [re, name] of map) if (re.test(h)) return name;
  return "Site · " + h;
}

function device(ua, w) {
  if (/bot|crawl|spider|slurp|preview|headless/i.test(ua)) return "bot";
  if (/iPad|Tablet/i.test(ua) || (w >= 600 && w < 1024 && /Mobi|Android/i.test(ua))) return "Tablette";
  if (/Mobi|iPhone|Android/i.test(ua)) return "Mobile";
  return "Ordinateur";
}

async function hit(req, env, raw) {
  let b = {};
  try { b = JSON.parse(raw || "{}"); } catch (e) {}
  const ua = req.headers.get("User-Agent") || "";
  const dev = device(ua, +b.w || 0);
  if (dev === "bot") return;
  const now = new Date(), day = now.toISOString().slice(0, 10);
  let refHost = "";
  try { refHost = b.r ? new URL(b.r).hostname : ""; } catch (e) {}
  const ip = req.headers.get("CF-Connecting-IP") || "";
  const vid = (await sha(ip + "|" + ua + "|" + day)).slice(0, 16);
  const cf = req.cf || {};
  await env.DB.prepare("INSERT INTO hits VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)").bind(
    now.getTime(), day, String(b.p || "/").slice(0, 200), String(b.l || "").slice(0, 10), String(b.r || "").slice(0, 300), refHost,
    classify(refHost), String(b.u || "").slice(0, 100), cf.country || "", cf.city || "", dev, vid, String(b.e || "").slice(0, 30), String(b.v || "").slice(0, 100)
  ).run();
}

// Le jeu (/jeu/jouer/, /en/game/play/, /es/juego/jugar/) : parties, victoires contre l'ordinateur, défis, clubs du jeu.
// jeu_partie = niveau ; jeu_fin = gagne|perdu + '|' + score + '|' + niveau ; jeu_club = cree|nom|ville, rejoint|nom, invite|nom
async function jeuStats(q, since, prev) {
  const JP = "path IN ('/jeu/jouer/','/en/game/play/','/es/juego/jugar/')";
  const NIV = "CASE WHEN ev_val LIKE '%facile' THEN 'facile' WHEN ev_val LIKE '%normal' THEN 'normal' WHEN ev_val LIKE '%pro' THEN 'pro' ELSE '?' END";
  const TOT = `SELECT SUM(ev='jeu_partie') parties, COUNT(DISTINCT CASE WHEN ev='jeu_partie' THEN vid||day END) joueurs,
      SUM(ev='jeu_fin') finies, SUM(ev='jeu_fin' AND ev_val LIKE 'gagne|%') gagnees, SUM(ev='jeu_fin' AND ev_val LIKE 'perdu|%') perdues,
      COUNT(DISTINCT CASE WHEN ev='' AND ${JP} THEN vid||day END) visiteurs, SUM(ev='jeu_defi') defis, SUM(ev='jeu_boutique') boutique, SUM(ev='jeu_interet') interets,
      SUM(ev='jeu_club' AND ev_val LIKE 'cree|%') clubs_crees, SUM(ev='jeu_club' AND ev_val LIKE 'rejoint|%') clubs_rejoints, SUM(ev='jeu_club' AND ev_val LIKE 'invite|%') clubs_invites
    FROM hits WHERE day>=? AND day<? AND (ev LIKE 'jeu%' OR (ev='' AND ${JP}))`;
  const CLUBS = `WITH c AS (SELECT ts, substr(ev_val,1,instr(ev_val,'|')-1) act, substr(ev_val,instr(ev_val,'|')+1) rest FROM hits WHERE ev='jeu_club' AND instr(ev_val,'|')>0),
      d AS (SELECT ts, act, CASE WHEN instr(rest,'|')>0 THEN substr(rest,1,instr(rest,'|')-1) ELSE rest END nom, CASE WHEN instr(rest,'|')>0 THEN substr(rest,instr(rest,'|')+1) ELSE '' END ville FROM c)
    SELECT nom k, MAX(CASE WHEN act='cree' THEN ville END) ville, MIN(CASE WHEN act='cree' THEN ts END) cree, SUM(act='cree') creations, SUM(act='rejoint') rejoints, SUM(act='invite') invites, MIN(ts) premier, MAX(ts) dernier
    FROM d WHERE nom<>'' GROUP BY nom ORDER BY (SUM(act='rejoint')+SUM(act='invite')+SUM(act='cree')) DESC, MAX(ts) DESC LIMIT 200`;
  const far = "9999-12-31";
  const [[tot], [old], parjour, niveaux, scores, defis, interets, clubs] = await Promise.all([
    q(TOT, since, far),
    q(TOT, prev, since),
    q(`SELECT day, SUM(ev='jeu_partie') parties, COUNT(DISTINCT CASE WHEN ev='jeu_partie' THEN vid END) joueurs, SUM(ev='jeu_fin' AND ev_val LIKE 'gagne|%') gagnees, SUM(ev='jeu_fin' AND ev_val LIKE 'perdu|%') perdues FROM hits WHERE day>=? AND ev IN ('jeu_partie','jeu_fin') GROUP BY day ORDER BY day`),
    q(`SELECT ${NIV} k, SUM(ev='jeu_partie') parties, SUM(ev='jeu_fin') finies, SUM(ev='jeu_fin' AND ev_val LIKE 'gagne|%') gagnees, SUM(ev='jeu_fin' AND ev_val LIKE 'perdu|%') perdues FROM hits WHERE day>=? AND ev IN ('jeu_partie','jeu_fin') GROUP BY k`),
    q(`SELECT ev_val k, COUNT(*) n FROM hits WHERE day>=? AND ev='jeu_fin' GROUP BY ev_val ORDER BY n DESC LIMIT 20`),
    q(`SELECT ev_val k, COUNT(*) n FROM hits WHERE day>=? AND ev='jeu_defi' GROUP BY ev_val ORDER BY n DESC LIMIT 30`),
    q(`SELECT ev_val k, COUNT(*) n FROM hits WHERE day>=? AND ev='jeu_interet' GROUP BY ev_val ORDER BY n DESC LIMIT 30`),
    q(CLUBS),
  ]);
  // détail des parties : jeu_fin = résultat|score|niveau|format|durée(s)|adversaire|vitesse|affichage|mode ; jeu_quit = score|format|durée|…
  const [fins, quits, villes, appareils] = await Promise.all([
    q(`SELECT ev_val v FROM hits WHERE day>=? AND ev='jeu_fin' ORDER BY ts DESC LIMIT 5000`),
    q(`SELECT ev_val v FROM hits WHERE day>=? AND ev='jeu_quit' ORDER BY ts DESC LIMIT 5000`),
    q(`SELECT CASE WHEN city<>'' THEN city||' '||country ELSE country END k, COUNT(*) n, COUNT(DISTINCT vid) joueurs FROM hits WHERE day>=? AND ev='jeu_partie' GROUP BY k ORDER BY n DESC LIMIT 40`),
    q(`SELECT dev k, COUNT(*) n FROM hits WHERE day>=? AND ev='jeu_partie' GROUP BY dev ORDER BY n DESC`),
  ]);
  const cnt = {}, inc = (g, k) => { if (!k) return; (cnt[g] = cnt[g] || {})[k] = (cnt[g][k] || 0) + 1; }, durs = [], qdurs = [];
  fins.forEach(r => { const p = String(r.v).split("|"); if (p.length < 9) return; inc("format", p[3]); const d = +p[4]; if (d > 20 && d < 7200) durs.push(d); inc("adversaire", p[5]); inc("vitesse", p[6]); inc("affichage", p[7]); inc("mode", p[8]); });
  quits.forEach(r => { const p = String(r.v).split("|"); const d = +p[2]; if (d > 0 && d < 7200) qdurs.push(d); inc("abandon_format", p[1]); });
  const med = a => { if (!a.length) return null; const s = [...a].sort((x, y) => x - y); return s[Math.floor(s.length / 2)]; };
  const avg = a => a.length ? Math.round(a.reduce((x, y) => x + y, 0) / a.length) : null;
  const detail = { n: durs.length, duree_moy: avg(durs), duree_med: med(durs), abandons: quits.length, abandon_duree_moy: avg(qdurs), cnt };
  return { tot, prev: old, parjour, niveaux, scores, defis, interets, clubs, villes, appareils, detail };
}

async function stats(url, env) {
  const days = Math.min(Math.max(+url.searchParams.get("days") || 30, 1), 365);
  const since = new Date(Date.now() - (days - 1) * 864e5).toISOString().slice(0, 10);
  const prev = new Date(Date.now() - (2 * days - 1) * 864e5).toISOString().slice(0, 10);
  const q = (sql, ...a) => { const st = env.DB.prepare(sql); return (sql.includes("?") ? st.bind(...(a.length ? a : [since])) : st).all().then(r => r.results); };
  const pv = "ev=''";
  const CAT = "CASE WHEN instr(src,' · ')>0 THEN substr(src,1,instr(src,' · ')-1) ELSE src END";
  // heure de Paris (UTC+1 l'hiver, +2 l'été)
  const H = "CAST(strftime('%H', ts/1000, 'unixepoch', CASE WHEN strftime('%m', ts/1000, 'unixepoch') BETWEEN '04' AND '10' THEN '+2 hours' ELSE '+1 hours' END) AS INTEGER)";
  const FIN = "ev='_fin' AND CAST(ev_val AS INTEGER) BETWEEN 3 AND 1800";
  const [[tot], [old], res] = await Promise.all([
    q(`SELECT COUNT(*) views, COUNT(DISTINCT vid||day) visitors FROM hits WHERE day>=? AND ${pv}`),
    q(`SELECT COUNT(*) views, COUNT(DISTINCT vid||day) visitors FROM hits WHERE day>=? AND day<? AND ${pv}`, prev, since),
    Promise.all([
      q(`SELECT day, COUNT(*) views, COUNT(DISTINCT vid) visitors FROM hits WHERE day>=? AND ${pv} GROUP BY day ORDER BY day`),
      q(`SELECT path k, COUNT(*) n, COUNT(DISTINCT vid||day) u FROM hits WHERE day>=? AND ${pv} GROUP BY path ORDER BY n DESC LIMIT 60`),
      q(`SELECT src k, COUNT(DISTINCT vid||day) n FROM hits WHERE day>=? AND ${pv} AND src<>'Interne' GROUP BY src ORDER BY n DESC LIMIT 40`),
      q(`SELECT ref k, COUNT(*) n FROM hits WHERE day>=? AND ${pv} AND ref<>'' AND src<>'Interne' GROUP BY ref ORDER BY n DESC LIMIT 40`),
      q(`SELECT utm k, COUNT(*) n FROM hits WHERE day>=? AND ${pv} AND utm<>'' GROUP BY utm ORDER BY n DESC LIMIT 20`),
      q(`SELECT country k, COUNT(DISTINCT vid||day) n FROM hits WHERE day>=? AND ${pv} GROUP BY country ORDER BY n DESC LIMIT 30`),
      q(`SELECT city||' ('||country||')' k, COUNT(DISTINCT vid||day) n FROM hits WHERE day>=? AND ${pv} AND city<>'' GROUP BY city, country ORDER BY n DESC LIMIT 30`),
      q(`SELECT device k, COUNT(DISTINCT vid||day) n FROM hits WHERE day>=? AND ${pv} GROUP BY device ORDER BY n DESC`),
      q(`SELECT lang k, COUNT(DISTINCT vid||day) n FROM hits WHERE day>=? AND ${pv} GROUP BY lang ORDER BY n DESC LIMIT 12`),
      q(`SELECT ev||CASE WHEN ev_val<>'' THEN ' · '||ev_val ELSE '' END k, COUNT(*) n FROM hits WHERE day>=? AND ev<>'' AND substr(ev,1,1)<>'_' GROUP BY ev, ev_val ORDER BY n DESC LIMIT 60`),
      q(`SELECT ts, path, src, city, country, device FROM hits WHERE day>=? AND ${pv} ORDER BY ts DESC LIMIT 30`),
      // nouveautés
      q(`SELECT day, ${CAT} cat, COUNT(*) n FROM (SELECT vid, day, src, MIN(ts) FROM hits WHERE day>=? AND ${pv} GROUP BY vid, day) GROUP BY day, cat`),
      q(`SELECT ${CAT} k, COUNT(*) n FROM (SELECT vid, day, src, MIN(ts) FROM hits WHERE day>=? AND ${pv} GROUP BY vid, day) GROUP BY k ORDER BY n DESC`),
      q(`SELECT path k, COUNT(*) n FROM (SELECT vid, day, path, MIN(ts) FROM hits WHERE day>=? AND ${pv} GROUP BY vid, day) GROUP BY path ORDER BY n DESC LIMIT 30`),
      q(`SELECT SUM(c=1) one, COUNT(*) n FROM (SELECT COUNT(*) c FROM hits WHERE day>=? AND ${pv} GROUP BY vid, day)`),
      q(`SELECT ${H} k, COUNT(DISTINCT vid||day) n FROM hits WHERE day>=? AND ${pv} GROUP BY k ORDER BY k`),
      q(`SELECT CAST(strftime('%w', day) AS INTEGER) k, COUNT(DISTINCT vid||day) n FROM hits WHERE day>=? AND ${pv} GROUP BY k ORDER BY k`),
      q(`SELECT AVG(CAST(ev_val AS INTEGER)) s, COUNT(*) n, AVG(CAST(substr(ev_val, instr(ev_val,'|')+1) AS INTEGER)) sc FROM hits WHERE day>=? AND ${FIN}`),
      q(`SELECT path k, ROUND(AVG(CAST(ev_val AS INTEGER))) s, ROUND(AVG(CAST(substr(ev_val, instr(ev_val,'|')+1) AS INTEGER))) sc, COUNT(*) n FROM hits WHERE day>=? AND ${FIN} GROUP BY path HAVING n>=1 ORDER BY n DESC LIMIT 40`),
      q(`SELECT ev k, COUNT(*) n FROM hits WHERE day>=? AND ev IN ('clic_newsletter','quiz_resultat','lecture_seance','fin_seance','notif_abonne','avis_envoye','telechargement_livret','clic_inscription','recherche_tournoi','recherche_prof','inscription_prof') GROUP BY ev`),
      q(`SELECT ev k, COUNT(*) n FROM hits WHERE day>=? AND day<? AND ev IN ('clic_newsletter','quiz_resultat','lecture_seance','fin_seance','notif_abonne','avis_envoye','telechargement_livret','clic_inscription','recherche_tournoi','recherche_prof','inscription_prof') GROUP BY ev`, prev, since),
      q(`SELECT ev_val k, SUM(ev='lecture_seance') lu, SUM(ev='mi_seance') mi, SUM(ev='fin_seance') fin, COUNT(DISTINCT CASE WHEN ev='lecture_seance' THEN vid||day END) u FROM hits WHERE day>=? AND ev IN ('lecture_seance','mi_seance','fin_seance') GROUP BY ev_val ORDER BY lu DESC`),
      // départs déçus : visites d'une seule page, quittée en moins de 15 s sans défiler
      q(`WITH s AS (SELECT vid, day FROM hits WHERE day>=? AND ${pv} GROUP BY vid, day HAVING COUNT(*)=1),
         f AS (SELECT vid, day, MAX(CAST(ev_val AS INTEGER)) d, MAX(CAST(substr(ev_val, instr(ev_val,'|')+1) AS INTEGER)) sc FROM hits WHERE day>=? AND ev='_fin' GROUP BY vid, day)
         SELECT COUNT(*) one, SUM(CASE WHEN f.d IS NOT NULL AND f.d<15 AND COALESCE(f.sc,0)<25 THEN 1 ELSE 0 END) quick, SUM(CASE WHEN f.d IS NOT NULL THEN 1 ELSE 0 END) mesure FROM s LEFT JOIN f ON f.vid=s.vid AND f.day=s.day`, since, since),
      // taux de départ par page d'entrée
      q(`SELECT path k, COUNT(*) n, SUM(CASE WHEN c=1 THEN 1 ELSE 0 END) one FROM (SELECT path, ROW_NUMBER() OVER (PARTITION BY vid, day ORDER BY ts) rn, COUNT(*) OVER (PARTITION BY vid, day) c FROM hits WHERE day>=? AND ${pv}) WHERE rn=1 GROUP BY path HAVING n>=3 ORDER BY n DESC LIMIT 40`),
      q(`SELECT (SELECT COUNT(*) FROM push_subs) push, (SELECT COUNT(*) FROM avis WHERE statut='publie') avis_pub, (SELECT COUNT(*) FROM avis WHERE statut='attente') avis_att, (SELECT COUNT(*) FROM hits WHERE ev='appli_invite' AND ev_val='accepted') installs`),
    ]),
  ]);
  const [series, pages, sources, refs, utm, countries, cities, devices, langs, events, live, chan_day, channels, landing, [bn], hours, wdays, [dur], page_dur, goals, goals_prev, videos, [qb], landb, [totals]] = res;
  const jeu = await jeuStats(q, since, prev);
  return { v: 2, jeu, days, since, views: tot.views, visitors: tot.visitors, prev: old, series, pages, sources, refs, utm, countries, cities, devices, langs, events, live,
    chan_day, channels, landing, bounce: bn && bn.n ? bn.one / bn.n : null, hours, wdays, dur: dur && dur.n ? Math.round(dur.s) : null, scroll: dur && dur.n ? Math.round(dur.sc) : null,
    page_dur, goals, goals_prev, videos, totals, quick: qb && qb.one ? { one: qb.one, quick: qb.quick || 0, mesure: qb.mesure || 0 } : null, landb };
}

// ---------- Annuaire des profs : inscription publique, modération dans la console ----------
const PROF_TABLE = "CREATE TABLE IF NOT EXISTS profs (id INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER, nom TEXT, type TEXT, ville TEXT, cp TEXT, dept TEXT, la REAL, lo REAL, url TEXT, email TEXT, niveaux TEXT, diplome TEXT, texte TEXT, statut TEXT, vid TEXT, maj TEXT)";
async function profDepot(req, env) {
  let b = {};
  try { b = JSON.parse(await req.text() || "{}"); } catch (e) { return [400, { error: "format" }]; }
  if (b.site) return [200, { ok: true }];
  const nom = clean(b.nom, 80), ville = clean(b.ville, 60), email = clean(b.email, 120).toLowerCase();
  let url = clean(b.url, 200); if (url && !/^https?:\/\//i.test(url)) url = "https://" + url;
  if (nom.length < 2 || ville.length < 2 || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) || b.accord !== true) return [400, { error: "champs" }];
  const type = ["prof", "club", "salle", "boutique"].includes(b.type) ? b.type : "prof";
  const la = Number(b.la), lo = Number(b.lo);
  const ip = req.headers.get("CF-Connecting-IP") || "", day = new Date().toISOString().slice(0, 10);
  const vid = (await sha(ip + "|prof|" + day)).slice(0, 16);
  await env.DB.prepare(PROF_TABLE).run();
  const [{ n }] = (await env.DB.prepare("SELECT COUNT(*) n FROM profs WHERE vid=?").bind(vid).all()).results;
  if (n >= 5) return [429, { error: "limite" }];
  await env.DB.prepare("INSERT INTO profs (ts,nom,type,ville,cp,dept,la,lo,url,email,niveaux,diplome,texte,statut,vid,maj) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)")
    .bind(Date.now(), nom, type, ville, clean(b.cp, 5), clean(b.dept, 3), isFinite(la) && la > 40 && la < 52 ? la : null, isFinite(lo) && lo > -6 && lo < 10 ? lo : null,
      url, email, clean(b.niveaux, 120), clean(b.diplome, 120), clean(b.texte, 500), "attente", vid, clean(b.maj, 80)).run();
  return [200, { ok: true }];
}

// ---------- Tournois et événements déclarés par les clubs : dépôt public, modération dans la console ----------
const EVENT_TABLE = "CREATE TABLE IF NOT EXISTS events (id INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER, nom TEXT, type TEXT, niveau TEXT, debut TEXT, fin TEXT, club TEXT, lieu TEXT, ville TEXT, cp TEXT, dept TEXT, la REAL, lo REAL, url TEXT, email TEXT, texte TEXT, lang TEXT, statut TEXT, vid TEXT, mail_ts INTEGER)";
async function eventDepot(req, env) {
  let b = {};
  try { b = JSON.parse(await req.text() || "{}"); } catch (e) { return [400, { error: "format" }]; }
  if (b.site) return [200, { ok: true }];
  const nom = clean(b.nom, 100), ville = clean(b.ville, 60), email = clean(b.email, 120).toLowerCase();
  const d = (v) => /^\d{4}-\d{2}-\d{2}$/.test(String(v || "")) ? String(v) : "";
  const debut = d(b.debut), fin = d(b.fin) || debut, today = new Date().toISOString().slice(0, 10);
  let url = clean(b.url, 200); if (url && !/^https?:\/\//i.test(url)) url = "https://" + url;
  if (nom.length < 3 || ville.length < 2 || !debut || fin < debut || fin < today || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) || b.accord !== true) return [400, { error: "champs" }];
  const type = ["tournoi", "club", "initiation", "stage", "autre"].includes(b.type) ? b.type : "autre";
  const la = Number(b.la), lo = Number(b.lo);
  const ip = req.headers.get("CF-Connecting-IP") || "", day = new Date().toISOString().slice(0, 10);
  const vid = (await sha(ip + "|event|" + day)).slice(0, 16);
  await env.DB.prepare(EVENT_TABLE).run();
  const [{ n }] = (await env.DB.prepare("SELECT COUNT(*) n FROM events WHERE vid=?").bind(vid).all()).results;
  if (n >= 8) return [429, { error: "limite" }];
  await env.DB.prepare("INSERT INTO events (ts,nom,type,niveau,debut,fin,club,lieu,ville,cp,dept,la,lo,url,email,texte,lang,statut,vid) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)")
    .bind(Date.now(), nom, type, clean(b.niveau, 60), debut, fin, clean(b.club, 80), clean(b.lieu, 120), ville, clean(b.cp, 5), clean(b.dept, 3),
      isFinite(la) && la > 40 && la < 52 ? la : null, isFinite(lo) && lo > -6 && lo < 10 ? lo : null, url, email, clean(b.texte, 500),
      ["fr", "en", "es"].includes(b.lang) ? b.lang : "fr", "attente", vid).run();
  return [200, { ok: true }];
}

// ---------- Avis des joueurs : dépôt public, modération dans la console, publication ----------
const clean = (v, n) => String(v || "").replace(/[\u0000-\u001f<>]/g, " ").replace(/\s+/g, " ").trim().slice(0, n);

// ---------- LOT-C : alertes tournois (handlers /alertes, voir worker/alertes-schema.sql) ----------

function alertToken() {
  const b = new Uint8Array(16);
  crypto.getRandomValues(b);
  return [...b].map((x) => x.toString(16).padStart(2, "0")).join("");
}

// stats.js n'a pas d'helper de page HTML : celui-ci sert la désinscription.
function pageMsg(titre, texte, h) {
  const html = `<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${titre} · Pickleball du Jour</title></head><body style="margin:0;background:#F3F5F8;font:16px/1.55 system-ui,sans-serif;color:#142A4C"><main style="max-width:560px;margin:0 auto;padding:32px 16px"><div style="background:#fff;border:1px solid #DCE3EC;border-radius:18px;padding:24px"><h1 style="font-size:22px;margin:0 0 10px">${titre}</h1><p style="margin:0">${texte}</p><p style="margin:16px 0 0"><a href="https://pickleballdujour.fr/tournois-pickleball/" style="color:#1F5FBF;font-weight:600">Voir les tournois</a></p></div></main></body></html>`;
  return new Response(html, { status: 200, headers: { "Content-Type": "text/html; charset=utf-8", ...h } });
}

const ALERTES_TABLE = "CREATE TABLE IF NOT EXISTS alertes_tournois (id INTEGER PRIMARY KEY AUTOINCREMENT, tournoi_id TEXT NOT NULL, tournoi_nom TEXT NOT NULL, tournoi_debut TEXT NOT NULL, email TEXT NOT NULL, type_alerte TEXT NOT NULL DEFAULT 'les-deux', token TEXT NOT NULL UNIQUE, created_at INTEGER NOT NULL, sent_ouverture INTEGER, sent_rappel_j7 INTEGER, sent_rappel_j2 INTEGER, statut TEXT NOT NULL DEFAULT 'actif')";

// ---------- Création publique d'une alerte : POST /alertes ----------

async function alerteCreate(req, env, h) {
  let d = {};
  try { d = JSON.parse(await req.text() || "{}"); } catch (e) {}
  // Pot de miel anti-robot (même principe que le champ « site » des dépôts) :
  // un humain ne le voit pas, on répond ok sans rien enregistrer.
  if (d.site) return json({ ok: true }, h);
  const email = clean(d.email, 120).toLowerCase();
  const tid = clean(d.tournoi_id, 120);
  const nom = clean(d.tournoi_nom, 160);
  const debut = clean(d.tournoi_debut, 10);
  const type = ["ouverture", "rappel", "les-deux"].includes(d.type_alerte) ? d.type_alerte : "les-deux";
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email) || !tid.startsWith("t-") || !/^\d{4}-\d{2}-\d{2}$/.test(debut) || d.consent !== true) {
    return json({ ok: false, err: "champs" }, h, 400);
  }
  await env.DB.prepare(ALERTES_TABLE).run();
  try {
    await env.DB.prepare(
      "INSERT INTO alertes_tournois (tournoi_id, tournoi_nom, tournoi_debut, email, type_alerte, token, created_at) VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7)"
    ).bind(tid, nom, debut, email, type, alertToken(), Date.now()).run();
  } catch (e) {
    // UNIQUE (tournoi_id, email, type_alerte) : déjà inscrit -> ok sans rien révéler
    return json({ ok: true, deja: true }, h);
  }
  return json({ ok: true }, h);
}

// ---------- Désinscription 1 clic : GET /alertes/desabo?token=… ----------

async function alerteDesabo(url, env, h) {
  const token = url.searchParams.get("token") || "";
  if (!/^[0-9a-f]{32}$/.test(token)) return pageMsg("Lien incomplet", "Ce lien de désinscription ne semble pas complet.", h);
  await env.DB.prepare(ALERTES_TABLE).run();
  const r = await env.DB.prepare(
    "UPDATE alertes_tournois SET statut = 'desabo' WHERE token = ?1 AND statut = 'actif'"
  ).bind(token).run();
  if (r.meta && r.meta.changes > 0) {
    return pageMsg("C'est fait", "Vous ne recevrez plus d'alerte pour ce tournoi. Vos autres alertes éventuelles restent actives ; pour tout arrêter, répondez « stop » à n'importe quel e-mail de Pickleball du Jour.", h);
  }
  return pageMsg("Déjà fait", "Cette alerte était déjà désactivée.", h);
}

// ---------- Admin : GET /alertes/admin?k= (liste) · POST (actions) ----------
// Utilisé par tools/alertes_envoi.py (tâche quotidienne). L'action « envoyer »
// insère la ligne mailq (kind = 'alertes', ref = id de l'alerte) ET horodate
// le champ sent_* dans la même requête : la tâche Gmail horaire enverra
// l'e-mail, et /mailq/done ne doit surtout pas retomber sur la branche profs
// (voir le micro-patch W4 de /mailq/done dans patch-worker.md).

async function alertesAdmin(req, env, h) {
  const k = new URL(req.url).searchParams.get("k") || "";
  if (!k || (await sha(k)) !== ADMIN_HASH) return json({ error: "code" }, h, 401);
  await env.DB.prepare(ALERTES_TABLE).run();
  if (req.method === "POST") {
    let b = {};
    try { b = JSON.parse(await req.text() || "{}"); } catch (e) {}
    const id = Math.round(+b.id);
    if (b.action === "envoyer") {
      const champ = ["sent_ouverture", "sent_rappel_j7", "sent_rappel_j2"].includes(b.champ) ? b.champ : null;
      const dest = clean(b.to, 120);
      if (!champ || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(dest) || !b.su || !b.body) return json({ error: "champs" }, h, 400);
      const a = (await env.DB.prepare("SELECT id, statut FROM alertes_tournois WHERE id=?").bind(id).all()).results[0];
      if (!a || a.statut !== "actif") return json({ error: "inactif" }, h, 409);
      await env.DB.prepare("DELETE FROM mailq WHERE kind='alertes' AND ref=? AND sent_ts IS NULL").bind(id).run();
      await env.DB.prepare("INSERT INTO mailq (ts,kind,ref,dest,su,body) VALUES (?,?,?,?,?,?)").bind(Date.now(), "alertes", id, dest, String(b.su).slice(0, 200), String(b.body).slice(0, 6000)).run();
      await env.DB.prepare(`UPDATE alertes_tournois SET ${champ}=? WHERE id=?`).bind(Date.now(), id).run();
      return json({ ok: true }, h);
    }
    if (b.action === "disparu") {
      await env.DB.prepare("UPDATE alertes_tournois SET statut = 'tournoi_disparu' WHERE id=? AND statut = 'actif'").bind(id).run();
      return json({ ok: true }, h);
    }
    return json({ error: "action" }, h, 400);
  }
  const r = await env.DB.prepare(
    "SELECT id, tournoi_id, tournoi_nom, tournoi_debut, email, type_alerte, token, sent_ouverture, sent_rappel_j7, sent_rappel_j2 FROM alertes_tournois WHERE statut = 'actif' ORDER BY id LIMIT 1000"
  ).all();
  return json({ alertes: r.results }, { ...h, "Cache-Control": "no-store" });
}
async function avisDepot(req, env) {
  let b = {};
  try { b = JSON.parse(await req.text() || "{}"); } catch (e) { return [400, { error: "format" }]; }
  if (b.site) return [200, { ok: true }];                       // champ piège anti-robots
  const nom = clean(b.nom, 40), ville = clean(b.ville, 40), niveau = clean(b.niveau, 20), texte = clean(b.texte, 600), note = Math.round(+b.note);
  if (nom.length < 2 || texte.length < 20 || !(note >= 1 && note <= 5) || b.accord !== true) return [400, { error: "champs" }];
  const ip = req.headers.get("CF-Connecting-IP") || "", day = new Date().toISOString().slice(0, 10);
  const vid = (await sha(ip + "|avis|" + day)).slice(0, 16);
  const [{ n }] = (await env.DB.prepare("SELECT COUNT(*) n FROM avis WHERE vid=?").bind(vid).all()).results;
  if (n >= 3) return [429, { error: "limite" }];
  let email = clean(b.email, 120).toLowerCase();
  if (email && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) email = "";
  const ins = () => env.DB.prepare("INSERT INTO avis (ts,nom,ville,niveau,note,texte,statut,vid,page,email) VALUES (?,?,?,?,?,?,?,?,?,?)")
    .bind(Date.now(), nom, ville, niveau, note, texte, "attente", vid, clean(b.page, 120), email).run();
  try { await ins(); } catch (e) { await env.DB.prepare("ALTER TABLE avis ADD COLUMN email TEXT").run().catch(() => {}); await ins(); }
  return [200, { ok: true }];
}

// Origine des inscrits d'une journée (heure de Paris), pour le suivi du coût par inscrit des pubs.
// Public : uniquement des comptes agrégés, aucune donnée personnelle (ni e-mail, ni ville, ni identifiant).
// Un inscrit = un visiteur du jour (vid) qui a vu la page merci (/merci/, /en/thanks/, /es/gracias/) ou déclenché inscription_newsletter.
// « pub » = ce visiteur est arrivé dans la journée par un lien publicitaire (utm pubnl, pubconcours, pubsite).
// Sinon, son origine = la source de sa première visite du jour hors pages internes et pages TinyPages.
const PUB_UTM = ["pubnl", "pubconcours", "pubsite"];
function parisBounds(jour) {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(jour || "");
  if (!m) return null;
  const off = t => { const p = new Intl.DateTimeFormat("en-GB", { timeZone: "Europe/Paris", hour12: false, year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit" }).formatToParts(new Date(t)); const g = k => +p.find(x => x.type === k).value; return Date.UTC(g("year"), g("month") - 1, g("day"), g("hour") % 24, g("minute")) - t; };
  const u0 = Date.UTC(+m[1], +m[2] - 1, +m[3]), u1 = u0 + 864e5;
  return [u0 - off(u0), u1 - off(u1)];
}
async function attrib(env, jour) {
  const b = parisBounds(jour);
  if (!b) return [400, { error: "jour=AAAA-MM-JJ" }];
  const [a0, a1] = b, pl = PUB_UTM.map(() => "?").join(",");
  const V = `SELECT vid,
      MAX(ev LIKE 'inscription_newsletter%' OR (ev='' AND path IN ('/merci/','/en/thanks/','/es/gracias/'))) ins,
      MAX(CASE WHEN utm IN (${pl}) THEN utm END) pub,
      (SELECT h2.src FROM hits h2 WHERE h2.vid=h.vid AND h2.ts>=? AND h2.ts<? AND h2.ev='' AND h2.src<>'Interne' AND h2.src NOT LIKE 'Site · %tinypages.co' ORDER BY h2.ts LIMIT 1) src
    FROM hits h WHERE ts>=? AND ts<? GROUP BY vid`;
  const args = [...PUB_UTM, a0, a1, a0, a1];
  const [o, t, s, u] = await Promise.all([
    env.DB.prepare(`WITH v AS (${V}) SELECT CASE WHEN pub IS NOT NULL THEN 'Pub · ' || pub ELSE COALESCE(src, 'Inconnu') END k, COUNT(*) n FROM v WHERE ins=1 GROUP BY k ORDER BY n DESC`).bind(...args).all(),
    env.DB.prepare(`SELECT COUNT(DISTINCT CASE WHEN ev='' THEN vid END) visiteurs, COUNT(DISTINCT CASE WHEN (ev LIKE 'inscription_newsletter%' OR (ev='' AND path IN ('/merci/','/en/thanks/','/es/gracias/'))) THEN vid END) inscrits FROM hits WHERE ts>=? AND ts<?`).bind(a0, a1).first(),
    env.DB.prepare(`SELECT src k, COUNT(DISTINCT vid) n FROM hits WHERE ts>=? AND ts<? AND ev='' GROUP BY src ORDER BY n DESC LIMIT 15`).bind(a0, a1).all(),
    env.DB.prepare(`SELECT utm k, COUNT(DISTINCT vid) n FROM hits WHERE ts>=? AND ts<? AND ev='' AND utm IN (${pl}) GROUP BY utm`).bind(a0, a1, ...PUB_UTM).all(),
  ]);
  const par = o.results || [];
  const pub = par.filter(r => String(r.k).startsWith("Pub · ")).reduce((x, r) => x + r.n, 0);
  return [200, { jour, fuseau: "Europe/Paris", visiteurs: t ? t.visiteurs : 0, inscrits: t ? t.inscrits : 0, inscrits_pub: pub,
    inscrits_par_origine: par, visiteurs_par_source: s.results || [], visiteurs_venus_des_pubs: u.results || [],
    note: "Inscrits mesurés par le site (page merci). Les inscriptions faites sans repasser par le site ne sont pas comptées ici." }];
}

export default {
  async scheduled(event, env, ctx) { ctx.waitUntil(dailyPush(env)); },
  async fetch(req, env, ctx) {
    const url = new URL(req.url), h = cors(req);
    if (req.method === "OPTIONS") return new Response(null, { headers: h });
    if (url.pathname === "/setup") { for (const s of SCHEMA) await env.DB.prepare(s).run(); return json({ ok: true }, h); }
    if (url.pathname === "/geo") { const c = req.cf || {}; const la = parseFloat(c.latitude), lo = parseFloat(c.longitude); return json(isFinite(la) && isFinite(lo) ? { la, lo, ville: c.city || "", pays: c.country || "" } : {}, { ...h, "Cache-Control": "private, no-store" }); }
    if (url.pathname === "/hit" && req.method === "POST") { const raw = await req.text().catch(() => ""); ctx.waitUntil(hit(req, env, raw).catch(() => {})); return new Response(null, { status: 204, headers: h }); }
    if (url.pathname === "/push/sub" && req.method === "POST") {
      let b = {}; try { b = JSON.parse(await req.text() || "{}"); } catch (e) {}
      const ep = String(b.endpoint || "");
      if (!/^https:\/\/[a-z0-9.-]+\//i.test(ep) || ep.length > 600) return json({ error: "endpoint" }, h, 400);
      await env.DB.prepare("INSERT OR REPLACE INTO push_subs (endpoint, ts, lang) VALUES (?,?,?)").bind(ep, Date.now(), String(b.lang || "fr").slice(0, 5)).run();
      return json({ ok: true }, h);
    }
    if (url.pathname === "/push/unsub" && req.method === "POST") {
      let b = {}; try { b = JSON.parse(await req.text() || "{}"); } catch (e) {}
      await env.DB.prepare("DELETE FROM push_subs WHERE endpoint=?").bind(String(b.endpoint || "")).run();
      return json({ ok: true }, h);
    }
    if (url.pathname.startsWith("/push/admin")) {
      const k = url.searchParams.get("k") || "";
      if (!k || (await sha(k)) !== ADMIN_HASH) return json({ error: "code" }, h, 401);
      if (url.searchParams.get("send") === "1") return json(await pushAll(env), h);
      if (url.searchParams.get("daily") === "1") return json(await dailyPush(env), h);
      const [{ n }] = (await env.DB.prepare("SELECT COUNT(*) n FROM push_subs").all()).results;
      return json({ abonnes: n }, h);
    }
    if (url.pathname === "/avis" && req.method === "POST") { const [st, d] = await avisDepot(req, env); return json(d, h, st); }
    if (url.pathname === "/nlvilles") { const k = url.searchParams.get("k") || ""; if (!k || (await sha(k)) !== ADMIN_HASH) return json({ error: "code" }, h, 401); const r = await env.DB.prepare("SELECT city, country, COUNT(DISTINCT vid||day) n FROM hits WHERE ev='' AND path IN ('/merci/','/en/thanks/','/es/gracias/') AND city<>'' GROUP BY city, country ORDER BY n DESC LIMIT 200").all().catch(() => ({ results: [] })); return json({ villes: r.results }, { ...h, "Cache-Control": "no-store" }); }
    if (url.pathname === "/attrib") { const [st, d] = await attrib(env, url.searchParams.get("jour") || ""); return json(d, { ...h, "Cache-Control": "no-store" }, st); }
    if (url.pathname === "/compteur") { const since = new Date(Date.now() - 29 * 864e5).toISOString().slice(0, 10); const r = await env.DB.prepare("SELECT COUNT(DISTINCT vid) n FROM hits WHERE day>=? AND ev=''").bind(since).first().catch(() => null); return json({ visiteurs_uniques_30j: r ? r.n : null }, { ...h, "Cache-Control": "no-store" }); }
    if (url.pathname === "/avis/publics") {
      const r = await env.DB.prepare("SELECT id, ts, nom, ville, niveau, note, texte FROM avis WHERE statut='publie' ORDER BY ts DESC LIMIT 60").all();
      return json({ avis: r.results }, { ...h, "Cache-Control": "public, max-age=120" });
    }
    if (url.pathname.startsWith("/avis/admin")) {
      const k = url.searchParams.get("k") || "";
      if (!k || (await sha(k)) !== ADMIN_HASH) return json({ error: "code" }, h, 401);
      if (req.method === "POST") {
        let b = {}; try { b = JSON.parse(await req.text() || "{}"); } catch (e) {}
        const id = Math.round(+b.id);
        if (b.action === "supprimer") await env.DB.prepare("DELETE FROM avis WHERE id=?").bind(id).run();
        else if (["publie", "refuse", "attente"].includes(b.action)) await env.DB.prepare("UPDATE avis SET statut=? WHERE id=?").bind(b.action, id).run();
        return json({ ok: true }, h);
      }
      const r = await env.DB.prepare("SELECT * FROM avis ORDER BY (statut='attente') DESC, ts DESC LIMIT 200").all();
      return json({ avis: r.results }, h);
    }
    // ---------- File d'e-mails de confirmation (fiches et événements publiés), envoyés par la tâche Gmail horaire ----------
    // ---------- Lecture réservée à la tâche « demande d'avis aux profs » (clé de la file d'e-mails) ----------
    if (url.pathname === "/avisprofs") {
      const k = url.searchParams.get("k") || "";
      if (!k || (await sha(k)) !== MAILQ_HASH) return json({ error: "code" }, h, 401);
      const p = await env.DB.prepare("SELECT * FROM profs WHERE statut='publie' ORDER BY id").all().catch(() => ({ results: [] }));
      const a = await env.DB.prepare("SELECT id, ts, nom, note, statut, page, email FROM avis ORDER BY ts DESC LIMIT 500").all().catch(() => ({ results: [] }));
      return json({ profs: p.results.map((x) => ({ id: x.id, nom: x.nom, type: x.type, statut: x.statut, email: x.email, mail_ts: x.mail_ts || null })), avis: a.results }, { ...h, "Cache-Control": "no-store" });
    }
    if (url.pathname.startsWith("/mailq")) {
      await env.DB.prepare("CREATE TABLE IF NOT EXISTS mailq (id INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER, kind TEXT, ref INTEGER, dest TEXT, su TEXT, body TEXT, sent_ts INTEGER)").run();
      const k = url.searchParams.get("k") || "", hk = k ? await sha(k) : "";
      if (url.pathname === "/mailq/admin") {
        if (hk !== ADMIN_HASH) return json({ error: "code" }, h, 401);
        if (req.method === "POST") {
          let b = {}; try { b = JSON.parse(await req.text() || "{}"); } catch (e) {}
          const kind = b.kind === "events" ? "events" : "profs", ref = Math.round(+b.ref), dest = clean(b.to, 120);
          if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(dest) || !b.su || !b.body) return json({ error: "champs" }, h, 400);
          await env.DB.prepare("DELETE FROM mailq WHERE kind=? AND ref=? AND sent_ts IS NULL").bind(kind, ref).run();
          await env.DB.prepare("INSERT INTO mailq (ts,kind,ref,dest,su,body) VALUES (?,?,?,?,?,?)").bind(Date.now(), kind, ref, dest, String(b.su).slice(0, 200), String(b.body).slice(0, 6000)).run();
          return json({ ok: true }, h);
        }
        const r = await env.DB.prepare("SELECT id, ts, kind, ref, dest, su, sent_ts FROM mailq ORDER BY id DESC LIMIT 300").all();
        return json({ q: r.results }, h);
      }
      if (hk !== MAILQ_HASH && hk !== ADMIN_HASH) return json({ error: "code" }, h, 401);
      if (url.pathname === "/mailq/done") {
        const id = Math.round(+url.searchParams.get("id"));
        const row = (await env.DB.prepare("SELECT kind, ref FROM mailq WHERE id=?").bind(id).all()).results[0];
        if (!row) return json({ error: "inconnu" }, h, 404);
        const now = Date.now();
        await env.DB.prepare("UPDATE mailq SET sent_ts=? WHERE id=?").bind(now, id).run();
        if (row.kind === "events") await env.DB.prepare("UPDATE events SET mail_ts=? WHERE id=?").bind(now, row.ref).run();
        else if (row.kind === "alertes") { /* déjà horodaté par /alertes/admin au moment de l'insertion dans mailq */ }
        else { try { await env.DB.prepare("ALTER TABLE profs ADD COLUMN mail_ts INTEGER").run(); } catch (e) {} await env.DB.prepare("UPDATE profs SET mail_ts=? WHERE id=?").bind(now, row.ref).run(); }
        return json({ ok: true, id }, { ...h, "Cache-Control": "no-store" });
      }
      const r = await env.DB.prepare("SELECT id, dest, su, body FROM mailq WHERE sent_ts IS NULL ORDER BY id LIMIT 20").all();
      return json({ a_envoyer: r.results }, { ...h, "Cache-Control": "no-store" });
    }
    if (url.pathname === "/alertes" && req.method === "POST") return alerteCreate(req, env, h);
    if (url.pathname === "/alertes/desabo") return alerteDesabo(url, env, h);
    if (url.pathname === "/alertes/admin") return alertesAdmin(req, env, h);
    if (url.pathname === "/events" && req.method === "POST") { const [st, d] = await eventDepot(req, env); return json(d, h, st); }
    if (url.pathname === "/events/publics") {
      await env.DB.prepare(EVENT_TABLE).run();
      const td = new Date().toISOString().slice(0, 10);
      const r = await env.DB.prepare("SELECT id, nom, type, niveau, debut, fin, club, lieu, ville, cp, dept, la, lo, url, texte FROM events WHERE statut='publie' AND fin>=? ORDER BY debut LIMIT 500").bind(td).all();
      return json({ events: r.results }, { ...h, "Cache-Control": "public, max-age=300" });
    }
    if (url.pathname.startsWith("/events/admin")) {
      const k = url.searchParams.get("k") || "";
      if (!k || (await sha(k)) !== ADMIN_HASH) return json({ error: "code" }, h, 401);
      await env.DB.prepare(EVENT_TABLE).run();
      if (req.method === "POST") {
        let b = {}; try { b = JSON.parse(await req.text() || "{}"); } catch (e) {}
        const id = Math.round(+b.id);
        if (b.action === "mail") await env.DB.prepare("UPDATE events SET mail_ts=? WHERE id=?").bind(Date.now(), id).run();
        else if (b.action === "supprimer") await env.DB.prepare("DELETE FROM events WHERE id=?").bind(id).run();
        else if (["publie", "refuse", "attente"].includes(b.action)) await env.DB.prepare("UPDATE events SET statut=? WHERE id=?").bind(b.action, id).run();
        return json({ ok: true }, h);
      }
      const r = await env.DB.prepare("SELECT * FROM events ORDER BY (statut='attente') DESC, debut LIMIT 500").all();
      return json({ events: r.results }, h);
    }
    if (url.pathname === "/profs" && req.method === "POST") { const [st, d] = await profDepot(req, env); return json(d, h, st); }
    if (url.pathname === "/profs/publics") {
      await env.DB.prepare(PROF_TABLE).run();
      const r = await env.DB.prepare("SELECT id, nom, type, ville, dept, la, lo, url, niveaux, diplome, texte, maj FROM profs WHERE statut='publie' ORDER BY ts DESC LIMIT 500").all();
      return json({ profs: r.results }, { ...h, "Cache-Control": "public, max-age=300" });
    }
    if (url.pathname.startsWith("/profs/admin")) {
      const k = url.searchParams.get("k") || "";
      if (!k || (await sha(k)) !== ADMIN_HASH) return json({ error: "code" }, h, 401);
      await env.DB.prepare(PROF_TABLE).run();
      if (req.method === "POST") {
        let b = {}; try { b = JSON.parse(await req.text() || "{}"); } catch (e) {}
        const id = Math.round(+b.id);
        if (b.action === "mail") {
          try { await env.DB.prepare("ALTER TABLE profs ADD COLUMN mail_ts INTEGER").run(); } catch (e) {}
          await env.DB.prepare("UPDATE profs SET mail_ts=? WHERE id=?").bind(Date.now(), id).run();
          return json({ ok: true }, h);
        }
        if (b.action === "supprimer") await env.DB.prepare("DELETE FROM profs WHERE id=?").bind(id).run();
        else if (["publie", "refuse", "attente"].includes(b.action)) await env.DB.prepare("UPDATE profs SET statut=? WHERE id=?").bind(b.action, id).run();
        return json({ ok: true }, h);
      }
      const r = await env.DB.prepare("SELECT * FROM profs ORDER BY (statut='attente') DESC, ts DESC LIMIT 500").all();
      return json({ profs: r.results }, h);
    }
    if (url.pathname === "/edito") {
      await env.DB.prepare(EDITO_TABLE).run();
      const r = await env.DB.prepare("SELECT id, statut, data, ts FROM edito").all();
      return json({ edito: r.results.map((x) => ({ ...x, data: JSON.parse(x.data || "{}") })) }, { ...h, "Cache-Control": "no-store" });
    }
    if (url.pathname === "/edito/admin" && req.method === "POST") {
      const k = url.searchParams.get("k") || "";
      if (!k || (await sha(k)) !== ADMIN_HASH) return json({ error: "code" }, h, 401);
      await env.DB.prepare(EDITO_TABLE).run();
      let b = {}; try { b = JSON.parse(await req.text() || "{}"); } catch (e) {}
      const id = String(b.id || "");
      if (!/^(conseil|lettre)-\d{4}-\d{2}-\d{2}$/.test(id)) return json({ error: "id" }, h, 400);
      const statut = ["valide", "a_valider"].includes(b.statut) ? b.statut : "a_valider";
      const data = JSON.stringify(b.data && typeof b.data === "object" ? b.data : {}).slice(0, 60000);
      await env.DB.prepare("INSERT OR REPLACE INTO edito (id, statut, data, ts) VALUES (?,?,?,?)").bind(id, statut, data, Date.now()).run();
      return json({ ok: true }, h);
    }
    // Inscriptions de la page TinyPages (thierry-garot-qfr5x.tinypages.co/inscription), envoyées en temps réel par le code personnalisé TinyPages (onTinyPagesEvent 'lead'). Lecture réservée à la console.
    if (url.pathname === "/nl/live") { await env.DB.prepare("CREATE TABLE IF NOT EXISTS nl_live (email TEXT PRIMARY KEY, prenom TEXT, pays TEXT, src TEXT, ts INTEGER)").run(); if (req.method === "POST") { let d = {}; try { d = JSON.parse(await req.text()); } catch (e) {} const em = String(d.email || "").trim().toLowerCase().slice(0, 160); if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em)) return json({ ok: false }, h, 400); await env.DB.prepare("INSERT OR IGNORE INTO nl_live (email, prenom, pays, src, ts) VALUES (?, ?, ?, ?, ?)").bind(em, String(d.prenom || "").trim().slice(0, 60), String((req.cf || {}).country || "").slice(0, 2), String(d.src || "").slice(0, 60), Date.now()).run(); return json({ ok: true }, h); } const k = url.searchParams.get("k") || ""; if (!k || (await sha(k)) !== ADMIN_HASH) return json({ error: "code" }, h, 401); const r = await env.DB.prepare("SELECT email e, prenom p, pays, ts FROM nl_live ORDER BY ts DESC LIMIT 1000").all(); return json({ live: r.results }, { ...h, "Cache-Control": "no-store" }); }
    if (url.pathname.startsWith("/nl/")) { await env.DB.prepare("CREATE TABLE IF NOT EXISTS nl_queue (id INTEGER PRIMARY KEY AUTOINCREMENT, email TEXT, lang TEXT, src TEXT, ts INTEGER, done INTEGER DEFAULT 0)").run(); if (url.pathname === "/nl/inscription" && req.method === "POST") { let d = {}; try { d = JSON.parse(await req.text()); } catch (e) {} const em = String(d.email || "").trim().toLowerCase().slice(0, 160); const lg = ["fr", "en", "es"].includes(d.lang) ? d.lang : "fr"; if (d.hp || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em)) return json({ ok: false }, h, 400); const ex = await env.DB.prepare("SELECT id FROM nl_queue WHERE email=? AND done=0").bind(em).first(); if (!ex) await env.DB.prepare("INSERT INTO nl_queue (email, lang, src, ts) VALUES (?, ?, ?, ?)").bind(em, lg, String(d.src || "").slice(0, 40), Date.now()).run(); return json({ ok: true }, h); } const t = url.searchParams.get("t") || ""; if (!t || (await sha(t)) !== "7e3f62ca8bc65b587ed37aee562a1c6ba6f66dc5693a528bf790c86ad775237f") return json({ error: "code" }, h, 401); if (url.pathname === "/nl/file") { const r = await env.DB.prepare("SELECT id, email, lang, src, ts FROM nl_queue WHERE done=0 ORDER BY id LIMIT 200").all(); return json({ file: r.results }, { ...h, "Cache-Control": "no-store" }); } if (url.pathname === "/nl/fait" && req.method === "POST") { let d = {}; try { d = JSON.parse(await req.text()); } catch (e) {} const ids = (d.ids || []).map(Number).filter(Boolean).slice(0, 200); for (const i of ids) await env.DB.prepare("UPDATE nl_queue SET done=1 WHERE id=?").bind(i).run(); return json({ ok: true, n: ids.length }, h); } return json({ error: "route" }, h, 404); }
    if (url.pathname === "/cmp") { const k = url.searchParams.get("k") || ""; if (!k || (await sha(k)) !== ADMIN_HASH) return json({ error: "code" }, h, 401); const W = async (a, b) => { const r = await env.DB.prepare("SELECT COUNT(DISTINCT CASE WHEN ev='' THEN vid||day END) visitors, SUM(ev='') views, COUNT(DISTINCT CASE WHEN ev LIKE 'inscription_newsletter%' THEN vid||day END) inscrits, SUM(ev='clic_inscription') clics, SUM(ev='telechargement_livret') livrets, SUM(ev='partage') partages, AVG(CASE WHEN ev='_fin' AND CAST(ev_val AS INTEGER) BETWEEN 3 AND 1800 THEN CAST(ev_val AS INTEGER) END) duree FROM hits WHERE ts>=? AND ts<?").bind(a, b).first(); const s = await env.DB.prepare("SELECT SUM(c=1) one, COUNT(*) n FROM (SELECT COUNT(*) c FROM hits WHERE ts>=? AND ts<? AND ev='' GROUP BY vid, day)").bind(a, b).first(); return { ...r, rebond: s && s.n ? s.one / s.n : null }; }; const p = n => +url.searchParams.get(n) || 0; const [A, B] = await Promise.all([W(p("a0"), p("a1")), W(p("b0"), p("b1"))]); return json({ a: A, b: B }, { ...h, "Cache-Control": "no-store" }); }
    if (url.pathname === "/stats") {
      const k = url.searchParams.get("k") || "";
      if (!k || (await sha(k)) !== ADMIN_HASH) return json({ error: "code" }, h, 401);
      return json(await stats(url, env), h);
    }
    return new Response("pickleballdujour-stats", { headers: h });
  },
};
