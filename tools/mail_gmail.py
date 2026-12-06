"""Prépare un e-mail HTML (lettre du dimanche, plan du bilan…) pour l'outil Gmail send_message.

Pourquoi : le connecteur Gmail supprime les images hébergées (<img src="https://...">) et la
propriété CSS « background: ». Résultat le 06/12/2026 : lettre reçue sans aucun schéma ni logo,
en-tête blanc sur blanc. Ce script ne change rien au contenu ni au rendu voulu :
  - chaque image https://pickleballdujour.fr/<chemin>.png devient une pièce jointe EN LIGNE (cid:attN),
    lue dans docs/<chemin>.png du dépôt ;
  - « background:#xxxxxx » devient « background-color:#xxxxxx » + attribut bgcolor.

Usage : python3 tools/lettre.py <date> | python3 tools/mail_gmail.py
Sortie JSON : {"objet", "html", "texte", "attachments": [...], "images": n, "images_manquantes": [...]}
  attachments = liste à passer telle quelle au champ « attachments » de send_message
  (content = référence de fichier sha256:<hex>:<chemin absolu>, inline = true).
Code 2 si une image manque.
"""
import hashlib, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://pickleballdujour.fr/"


def convertir(html):
    chemins, manquantes, pj = [], [], []

    def img(m):
        chemin = m.group(1)
        if chemin not in chemins:
            chemins.append(chemin)
        return f'src="cid:att{chemins.index(chemin)}"'

    html = re.sub(r'src="' + re.escape(SITE) + r'([^"]+?\.(?:png|jpg|jpeg|gif))"', img, html)
    for i, chemin in enumerate(chemins):
        f = os.path.join(ROOT, "docs", chemin)
        if not os.path.isfile(f):
            manquantes.append(chemin)
            continue
        h = hashlib.sha256(open(f, "rb").read()).hexdigest()
        ext = chemin.rsplit(".", 1)[1].lower()
        pj.append({"content": f"sha256:{h}:{os.path.abspath(f)}", "filename": os.path.basename(chemin),
                   "mimeType": "image/" + ("jpeg" if ext in ("jpg", "jpeg") else ext), "inline": True})

    def fond(m):
        tag = m.group(0)
        c = re.search(r'background:\s*(#[0-9a-fA-F]{3,6})', tag)
        if not c:
            return tag
        tag = tag.replace(c.group(0), "background-color:" + c.group(1))
        if "bgcolor=" not in tag:
            tag = re.sub(r'^<(\w+)', lambda t: f'<{t.group(1)} bgcolor="{c.group(1)}"', tag)
        return tag

    html = re.sub(r'<\w+[^>]*background:\s*#[0-9a-fA-F]{3,6}[^>]*>', fond, html)
    return html, pj, manquantes, len(chemins)


if __name__ == "__main__":
    d = json.load(sys.stdin)
    d["html"], d["attachments"], d["images_manquantes_pj"], d["images"] = convertir(d["html"])
    print(json.dumps(d, ensure_ascii=False))
    sys.exit(2 if d["images_manquantes_pj"] else 0)
