import hashlib, re, sys
from pathlib import Path as P
from collections import Counter,defaultdict
S=P(__file__).resolve().parent
Y=P.home()/'ym4d-lead'
A=Y/'papers/openai-math-2026-12-12/repo'
B=Y/'papers/alpoge-2026-12-07'
R=Y/'papers/alpoge-rh'
L=Y/'clone/.claude/science/physics-loops/ym4d-hard-route-20261030'
W=Y/'grok-testcheck/dl/jw-official/yangmills.pdf'
codes=['H','Z','A','P','E','M','S','T','B','L','R','pS','V']
books={k:p/'build/main.tex' for k,p in zip(codes,sorted((A/'preprints').glob('*/')))}
books.update({'Ru':R/'zeta-paper_v2.tex','Sr':R/'news-after-2026-11-22/rh-outline-v1.5.tex'})
def h(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def main():
 with (S/'sources.tsv').open('w') as out:
  for p in (A/'README.md',A/'history.md',A/'CONTENTS.md',B/'announcement.txt',W,R/'remark.pdf',*sorted((B/'dl/statements_only').glob('*.lean')),*sorted(R.rglob('*.tex')),*sorted(R.rglob('zeta*.pdf')),*sorted(R.rglob('rh-outline*.pdf')),*sorted((A/'preprints').rglob('*.tex')),*sorted((A/'preprints').rglob('paper.pdf')),L/'GOAL.md',L/'library/cmtev-skeleton-r1.md',L/'library/cmtev-contract-r8.md',*sorted((L/'library').glob('cmtex-*.md'))):
   print(h(p),p.relative_to(Y),sep='\t',file=out)
 with (S/'codes.tsv').open('w') as out, (S/'sections.tsv').open('w') as sec:
  for k,p in books.items():
   print(k,p.relative_to(Y),sep='\t',file=out)
   for q in (sorted(p.parent.glob('*.tex')) if k=='E' else [p]):
    for i,line in enumerate(q.read_text().splitlines(),1):
     if re.match(r'\s*\\(?:part|chapter|(?:sub){0,3}section)\b',line):
      print(k+('.'+q.stem if k=='E' else ''),i,line.strip(),sep='\t',file=sec)
 with (S/'lean_files.tsv').open('w') as out:
  counts=Counter()
  for top in ['OAI','ComparatorChallenges']:
   for p in sorted((A/'lean'/top).rglob('*.lean')):
    rel=p.relative_to(A/'lean')
    k='/'.join(rel.parts[:3]) if top=='OAI' else top
    s=p.read_text()
    print(rel,len(s.splitlines()),len(re.findall(r'(?m)^\s*(?:private |public |protected |noncomputable )*(?:theorem|lemma|instance|def|class|structure|inductive|abbrev)\b',s)),hashlib.sha256(s.encode()).hexdigest(),sep='\t',file=out)
    counts[k]+=1
  print(counts)
if __name__=='__main__':main()
