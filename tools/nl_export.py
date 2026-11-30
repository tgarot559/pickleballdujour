"""Export chiffré des inscrits à la newsletter pour la console admin (onglet Newsletter).

Usage : python3 tools/nl_export.py < contacts.json
contacts.json : contacts TinyPages (email, firstName, countryCode, isSubscribed, unsubscribedAt,
createdAt, tags[{name, addedAt}]) ; seuls ceux tagués « Pickleball du Jour » ou « PBJ désinscrit » sont gardés.
Chiffrement : AES-GCM (clé aléatoire) + clé enveloppée en RSA-OAEP avec tools/nl_pub.pem.
Seule la console, avec son code d'accès, peut ouvrir la clé privée (static/root/admin-nl.key).
Aucun secret n'est nécessaire pour lancer ce script.
"""
import base64, datetime, json, os, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
raw = json.load(sys.stdin)
if isinstance(raw, dict):
    raw = raw.get("data", [])
out, seen = [], set()
for c in raw:
    e = (c.get("email") or "").lower()
    if not e or e in seen:
        continue
    tags = {t.get("name"): t.get("addedAt") for t in c.get("tags", [])}
    if "Pickleball du Jour" not in tags and "PBJ désinscrit" not in tags:
        continue
    seen.add(e)
    out.append({
        "e": e, "p": (c.get("firstName") or "").strip(), "pays": c.get("countryCode") or "",
        "ok": bool(c.get("isSubscribed")) and "PBJ désinscrit" not in tags,
        "le": c.get("createdAt") or tags.get("Pickleball du Jour") or "",
        "bv": bool(tags.get("PBJ bienvenue envoyée")), "off": c.get("unsubscribedAt") or tags.get("PBJ désinscrit") or "",
    })
out.sort(key=lambda x: x["le"], reverse=True)
data = json.dumps({"maj": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), "inscrits": out}, ensure_ascii=False).encode()
pub = serialization.load_pem_public_key(open(os.path.join(ROOT, "tools", "nl_pub.pem"), "rb").read())
key, iv = AESGCM.generate_key(256), os.urandom(12)
ek = pub.encrypt(key, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))
b = lambda x: base64.b64encode(x).decode()
blob = json.dumps({"v": 2, "k": b(ek), "i": b(iv), "d": b(AESGCM(key).encrypt(iv, data, None))})
for p in (os.path.join(ROOT, "static", "root", "admin-nl.enc"), os.path.join(ROOT, "docs", "admin-nl.enc")):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(blob)
print(f"{len(out)} inscrits exportés ({sum(1 for x in out if x['ok'])} actifs)")
