"""E-mails aux clubs publiés (le CSV et les adresses restent HORS du dépôt).
  python3 tools/clubs_emails.py a_envoyer <csv> [N]   -> dep|nom_liste|nom_publie|commune|email|lien_fiche (clubs publiés jamais contactés)
  python3 tools/clubs_emails.py note <dep> <nom_liste> <statut>   -> ajoute/maj content/clubs_contact.py (envoyé|répondu|confirmé|stop)"""
import csv,sys,os,re,datetime
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,R); sys.path.insert(0,os.path.join(R,'tools'))
from content.clubs import CLUBS
from content.clubs_ecartes import ECARTES
from content.clubs_contact import CONTACTS
from mapview import club_id
def norm(s):
    import unicodedata
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    s=re.sub(r"[^a-z0-9]+"," ",s)
    return ' '.join(x for x in s.split() if x not in {'tc','tennis','club','as','us','association'})
def dep(d): d=str(d).strip(); return d.zfill(2) if d.isdigit() else d
P=os.path.join(R,'content','clubs_contact.py')
if sys.argv[1]=='note':
    d,n,st=dep(sys.argv[2]),sys.argv[3],sys.argv[4]; s=open(P).read()
    rows=[c for c in CONTACTS if not (dep(c[0])==d and norm(c[1])==norm(n))]
    old=[c for c in CONTACTS if dep(c[0])==d and norm(c[1])==norm(n)]
    rows.append((d,n,old[0][2] if old else datetime.date.today().isoformat(),st))
    body=''.join(f"    {r!r},\n" for r in rows)
    open(P,'w').write(s[:s.index('CONTACTS = [')]+'CONTACTS = [\n'+body+']\n'); sys.exit()
pub={(dep(c[3]),norm(c[0])):(c[0],c[2],dep(c[3])) for c in CLUBS}
for e in ECARTES:
    m=re.match(r"publié sous « (.*) »",e[2])
    if m and (dep(e[0]),norm(m.group(1))) in pub: pub[(dep(e[0]),norm(e[1]))]=pub[(dep(e[0]),norm(m.group(1)))]
done={(dep(c[0]),norm(c[1])) for c in CONTACTS}
N=int(sys.argv[3]) if len(sys.argv)>3 else 20; out=[]; seen=set()
for r in csv.DictReader(open(sys.argv[2],encoding='utf-8-sig'),delimiter=';'):
    k=(dep(r['dep']),norm(r['club'])); em=(r.get('email') or '').strip()
    if k in pub and k not in done and k not in seen and '@' in em:
        seen.add(k); n,c,d=pub[k]
        out.append('|'.join([d,r['club'].strip(),n,c,em,f"https://pickleballdujour.fr/carte/?club={club_id(n,d)}"]))
print(len(out),file=sys.stderr)
print('\n'.join(out[:N]))
