"""Check local links, receipts and identifiers. Does not rerun any proof."""
from pathlib import Path
import csv, re
p=Path("attack.md").read_text()
links=set(re.findall(r'\]\(([^)]+)\)',p))
missing=[x for x in links if not Path(x).is_file()]
print("links",len(links),"missing",missing)
print("summary words including prompt",len(p.split("## Work\n")[0].split()))
print("display delimiters",p.count('\\['),p.count('\\]'))
print("inline delimiters",p.count('\\('),p.count('\\)'))
files=sorted(Path('work').glob('*.lean'))
total=0
for path in files:
 s=path.read_text()
 decl=re.findall('^theorem (\\w+)',s,re.M)
 reported=re.findall('^#print axioms (\\w+)',s,re.M)
 logs=path.with_suffix('.log').read_text()
 assert decl and decl==reported, path
 assert all(("."+t+"'") in logs for t in decl),path
 assert not re.search(r'\bsorry|native_decide|error:|^axiom ',s+logs,re.M),path
 total+=len(decl)
 print(path.name,len(decl),"matching theorem receipts")
print("total",total)
def keys(name):
 rows=[r['file'] for r in csv.DictReader(open(name),delimiter='\t')]
 assert len(set(rows))==len(rows),name
 return set(rows)
full=keys('drafts/new-tools.tsv')
assert full==keys('work/screen.tsv')
judged=keys('work/judgments.tsv')
decay={r['file'] for r in csv.DictReader(open('drafts/new-tools.tsv'),delimiter='\t') if r['kind']=='decay-and-gaps'}
assert judged==keys('work/near.tsv')|decay
assert judged<=full
print(len(full),"routed",len(judged),"judged",len(decay),"decay")
assert not missing
