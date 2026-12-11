"""Export chiffré des e-mails pickleball de Thierry pour la messagerie de la console (/admin/messagerie/).

Usage : python3 tools/mails_export.py fils.json [--garder ID,ID,...]
fils.json : liste de fils Gmail tels que renvoyés par get_thread (PLAIN_TEXT), à mettre à jour ou ajouter.
--garder : identifiants de tous les fils encore dans la fenêtre (60 jours) ; les autres sont retirés.
           Sans --garder, aucun fil n'est retiré.

Chaque fil est chiffré à part (AES-GCM, clé enveloppée en RSA-OAEP avec tools/nl_pub.pem), comme la liste
des inscrits : seule la console, avec son code d'accès, peut les lire. Le fichier garde, en clair, l'identifiant
Gmail du fil et celui de son dernier message (rien de personnel), pour que la tâche programmée ne relise que
les fils qui ont bougé :  python3 tools/mails_export.py --index  affiche {id_fil: id_dernier_message}.
Aucun secret n'est nécessaire pour lancer ce script.
"""
import base64, datetime, json, os, re, sys, urllib.parse, html
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CIBLES = [os.path.join(ROOT, "static", "root", "admin-mails.enc"), os.path.join(ROOT, "docs", "admin-mails.enc")]
MOI = {"thierrygarot17@gmail.com", "thierry.garot.17@gmail.com", "contact@pickleballdujour.fr"}


def charger():
    try:
        return json.load(open(CIBLES[0], encoding="utf-8"))
    except Exception:
        return {"v": 3, "maj": "", "fils": {}}


def adresse(s):
    m = re.search(r"[\w.+'-]+@[\w-]+(\.[\w-]+)+", s or "")
    return m.group(0).lower() if m else (s or "").lower()


def moi(a):
    a = adresse(a)
    return a in MOI or a.replace(".", "") == "thierrygarot17@gmailcom"


def nettoyer(t):
    """Garde le message lui-même, sans l'historique cité ni les pieds de page."""
    t = (t or "").replace("\r", "")
    t = re.sub(r"https://www\.google\.com/url\?q=([^&\s]+)&[^\s)]*", lambda m: urllib.parse.unquote(m.group(1)), t)
    coupe = re.search(r"(?m)^(>|Le .{3,120}a écrit ?:|On .{3,120}wrote:|El .{3,120}escribió:|-{2,} ?Original Message|-{3,} ?Message d'origine|-{5,} ?(mail transféré|Forwarded message)|De ?: .+\n(À|A|Envoyé|Date) ?:|From: .+\n(To|Sent|Date):)", t)
    if coupe and coupe.start() > 0:
        t = t[: coupe.start()]
    t = re.sub(r"\n{3,}", "\n\n", t).strip()
    return t[:4000]


def categorie(sujet, de):
    s = (sujet or "").lower()
    if re.search(r"tournoi|tournament|torneo", s):
        return "tournois"
    if re.search(r"boutique|shop|tienda|pickle master", s):
        return "boutiques"
    if re.search(r"club|carte du pickleball|pour les joueurs|est en ligne", s):
        return "clubs"
    if re.search(r"livret|lettre|plan pickleball|booklet|cuaderno|newsletter|concours", s):
        return "lecteurs"
    if re.search(r"prof|coach|enseign|bpjeps|partenariat|partner", s):
        return "pros"
    return "autres"


def fil(t):
    msgs = []
    for m in t.get("messages") or []:
        de = m.get("sender") or ""
        noms = m.get("addressDisplayNames") or {}
        if isinstance(noms, list):
            noms = {adresse(x.get("emailAddress")): x.get("displayName") for x in noms if isinstance(x, dict)}
        msgs.append({
            "id": m.get("id"), "de": adresse(de), "nom": noms.get(de) or noms.get(adresse(de)) or "",
            "a": [adresse(x) for x in (m.get("toRecipients") or [])], "cc": [adresse(x) for x in (m.get("ccRecipients") or [])],
            "ts": m.get("date") or "", "sujet": m.get("subject") or "", "sens": "out" if moi(de) else "in",
            "texte": nettoyer(m.get("plaintextBody") or html.unescape(m.get("snippet") or "")), "url": m.get("viewUrl") or "",
            "nonlu": "UNREAD" in (m.get("labelIds") or []),
        })
    msgs = [m for m in msgs if m["id"]]
    msgs.sort(key=lambda m: m["ts"])
    if not msgs:
        return None
    entrants = [m for m in msgs if m["sens"] == "in"]
    if not entrants:
        return None  # e-mail envoyé sans réponse : rien à traiter
    e = entrants[0]
    if re.match(r"(auto|automatic|réponse automatique|absence)", e["sujet"], re.I) or re.search(r"mailer-daemon|no-?reply|postmaster", e["de"]):
        return None
    sujet = re.sub(r"^((re|tr|fwd?|rv) ?: ?)+", "", msgs[0]["sujet"], flags=re.I)
    return {
        "id": t.get("id"), "sujet": sujet, "contact": e["de"], "nom": e["nom"] or e["de"].split("@")[0],
        "cat": categorie(sujet, e["de"]), "dernier": msgs[-1]["ts"], "a_repondre": msgs[-1]["sens"] == "in",
        "non_lu": sum(1 for m in msgs if m["sens"] == "in" and m["nonlu"]),
        "url": t.get("viewUrl") or msgs[-1]["url"], "msgs": msgs,
    }


def chiffrer(pub, obj):
    key, iv = AESGCM.generate_key(256), os.urandom(12)
    ek = pub.encrypt(key, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))
    b = lambda x: base64.b64encode(x).decode()
    return {"k": b(ek), "i": b(iv), "d": b(AESGCM(key).encrypt(iv, json.dumps(obj, ensure_ascii=False).encode(), None))}


def main():
    base = charger()
    if "--index" in sys.argv:
        print(json.dumps({k: v.get("last") for k, v in base["fils"].items()}))
        return
    entree = json.load(open(sys.argv[1], encoding="utf-8")) if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else []
    if isinstance(entree, dict):
        entree = entree.get("threads") or [entree]
    pub = serialization.load_pem_public_key(open(os.path.join(ROOT, "tools", "nl_pub.pem"), "rb").read())
    ajoutes = ignores = 0
    for t in entree:
        f = fil(t)
        last = max(((m.get("date") or "", m.get("id")) for m in t.get("messages") or [{}]), default=("", None))[1]
        if not f:
            ignores += 1
            base["fils"][t.get("id")] = {"last": last, "vide": 1}  # mémorisé pour ne pas le relire
            continue
        base["fils"][f["id"]] = {"last": last, "ts": f["dernier"], **chiffrer(pub, f)}
        ajoutes += 1
    if "--garder" in sys.argv:
        garder = set(sys.argv[sys.argv.index("--garder") + 1].split(","))
        for k in [k for k in base["fils"] if k not in garder]:
            del base["fils"][k]
    base["v"], base["maj"] = 3, datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    txt = json.dumps(base, ensure_ascii=False)
    for p in CIBLES:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write(txt)
    n = sum(1 for v in base["fils"].values() if not v.get("vide"))
    print(f"{ajoutes} fil(s) mis à jour, {ignores} ignoré(s) (sans réponse ou automatique) ; {n} conversation(s) dans la messagerie")


if __name__ == "__main__":
    main()
