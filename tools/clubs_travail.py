"""Liste de travail de la carte des clubs : python3 tools/clubs_travail.py <csv dep;club;commune> [N].
Affiche le nombre de clubs restants puis les N suivants (dep|club|commune). Le CSV reste hors du dépôt (il contient des e-mails)."""
import csv,sys,re,unicodedata,difflib
import os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from content.clubs import CLUBS
from content.clubs_ecartes import ECARTES
from content.profs import LIST
STOP={'tc','tennis','club','as','us','association','de','du','des','la','le','les','l','d','et'}
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    s=re.sub(r"[^a-z0-9]+"," ",s)
    s=re.sub(r"\btennis club\b"," ",s)
    w=[x for x in s.split() if x not in {'tc','tennis','club','as','us','association'}]
    return ' '.join(w)
def dep(d): d=d.strip(); return d.zfill(2) if d.isdigit() else d
seen={(dep(x[3]),norm(x[0])) for x in CLUBS}|{(dep(x[0]),norm(x[1])) for x in ECARTES}|{(dep(x[3]),norm(x[0])) for x in LIST}
PUB=[(dep(x[3]),norm(x[2]).replace(' ',''),norm(x[0])) for x in list(CLUBS)]
def deja(k,commune):
    c=norm(commune).replace(' ','')
    return any(d==k[0] and (cc[:6]==c[:6]) and difflib.SequenceMatcher(None,n,k[1]).ratio()>0.6 for d,cc,n in PUB)
rows=list(csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'),delimiter=';'))
out=[];keys=set()
for r in rows:
    k=(dep(r['dep']),norm(r['club']))
    if k in seen or k in keys or deja(k,r['commune']): continue
    dupe=False
    for o in out:
        if o[0]==k[0] and o[2].lower()==r['commune'].strip().lower() and difflib.SequenceMatcher(None,o[3],k[1]).ratio()>0.85: dupe=True;break
    if dupe: continue
    keys.add(k); out.append((k[0],r['club'].strip(),r['commune'].strip(),k[1]))
pri=['33','44','69','75','92','94','31','13','34','35','59','06','67','38','49','37','21']
out.sort(key=lambda o:(pri.index(o[0]) if o[0] in pri else 99))
print(len(out),file=sys.stderr)
for o in out[:int(sys.argv[2]) if len(sys.argv)>2 else 30]: print('|'.join(o[:3]))
