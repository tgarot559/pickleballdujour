"""Export chiffré des inscrits à la newsletter pour la console admin.

Usage : python3 tools/nl_export.py <code-console> < contacts.json
contacts.json : liste de contacts TinyPages (champs email, firstName, countryCode, isSubscribed,
unsubscribedAt, createdAt, tags[{name, addedAt}]) — seuls ceux tagués « Pickleball du Jour » sont gardés.
Écrit static/root/admin-nl.enc et docs/admin-nl.enc (AES-GCM, clé PBKDF2-SHA256 du code de la console,
200 000 itérations). Rien n'est lisible sans le code : le fichier peut être publié.
"""
import base64, datetime, json, os, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
code = sys.argv[1]
raw = json.load(sys.stdin)
if isinstance(raw, dict):
    raw = raw.get("data", [])
out = []
for c in raw:
    tags = {t.get("name"): t.get("addedAt") for t in c.get("tags", [])}
    if "Pickleball du Jour" not in tags and "PBJ désinscrit" not in tags:
        continue
    out.append({
        "e": c.get("email", ""), "p": (c.get("firstName") or "").strip(), "pays": c.get("countryCode") or "",
        "ok": bool(c.get("isSubscribed")) and "PBJ désinscrit" not in tags,
        "le": c.get("createdAt") or tags.get("Pickleball du Jour") or "",
        "bv": bool(tags.get("PBJ bienvenue envoyée")), "off": c.get("unsubscribedAt") or tags.get("PBJ désinscrit") or "",
    })
out.sort(key=lambda x: x["le"], reverse=True)
data = json.dumps({"maj": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), "inscrits": out}, ensure_ascii=False).encode()
salt, iv = os.urandom(16), os.urandom(12)
key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=200000).derive(code.encode())
ct = AESGCM(key).encrypt(iv, data, None)
blob = json.dumps({"v": 1, "s": base64.b64encode(salt).decode(), "i": base64.b64encode(iv).decode(), "d": base64.b64encode(ct).decode()})
for p in (os.path.join(ROOT, "static", "root", "admin-nl.enc"), os.path.join(ROOT, "docs", "admin-nl.enc")):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(blob)
print(f"{len(out)} inscrits exportés ({sum(1 for x in out if x['ok'])} actifs)")
