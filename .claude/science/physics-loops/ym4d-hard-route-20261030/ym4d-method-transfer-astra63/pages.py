from inventory import *
import json
for k in ('E',):
 for p in books[k].parent.glob('*.tex'):books[k+'.'+p.stem]=p
for p in sorted((B/'dl/statements_only').glob('*.lean')):books['@'+p.stem]=p
dl=S.parent/'dl'
supp={}
for code,prefix in [('O3','The-canonical-'),('O4','Exact-mass-'),('S4','Sharp-mass-'),('On','Exponential-decay'),('LP','Strongly-poly'),('C','Circuit-lower'),('D','Polynomial-mono'),('MM','The-matrix')]:
 root=next(dl.glob(prefix+'*'))
 for path in sorted(root.rglob('*.tex')):
  label=code+'.'+path.stem
  if label in supp:label+='.'+path.parent.name
  supp[label]=path
 supp[code+'.readme']=root/'README.md'
supp.update({'Heis':S/'Hferro.txt','Pi':S/'pi.txt','MP':dl/'mezard-parisi-formula.tex/mezard-parisi-formula.tex'})
books.update(supp)
if sys.argv[1]=='index':
 with (S/'otherbooks.tsv').open('w') as out,(S/'othersections.tsv').open('w') as sec:
  for k,p in supp.items():
   print(k,p.relative_to(S.parent),sep='\t',file=out)
   for i,line in enumerate(p.read_text().splitlines(),1):
    if re.match(r'\s*\\(?:part|chapter|(?:sub){0,3}section)\b',line):
     print(k,i,line.strip(),sep='\t',file=sec)
 sys.exit(0)
todo=S/'ranges.json'
if not todo.exists():
 readings={}
else:readings=json.loads(todo.read_text())
def read(spec):
 k,_,nums=spec.partition(':')
 if k not in books:raise ValueError(spec)
 p=books[k]
 s=p.read_text().splitlines()
 a,_,b=nums.partition('-')
 a=int(a or 1)
 b=int(b or len(s))
 assert b<=len(s) and 1<=a and b>=a
 print(f'===== {k} {a}–{b} / {len(s)} =====')
 for i,l in enumerate(s[a-1:b],a):
  if i%20==0 or re.search(r'^\s*\\(?:part|chapter|(?:sub){0,3}section|begin\{(?:def|th|prop|lem|cor|exam|rem))',l) or (k[0]=='@' and re.match(r'^(?:noncomputable |private |protected )*(?:theorem|def|lemma|abbrev|structure) ',l)):print(i,end=' ')
  if l.strip():print(l.strip())
  elif i%20==0:print()
 readings.setdefault(k,[]).append([a,b])
if sys.argv[1]=='list':
 for k,p in books.items():
  if k=='E' or k=='E.main':continue
  lines=p.read_text().splitlines()
  n=len(lines);v=set(range(1,n+1))
  for a,b in readings.get(k,[]):v.difference_update(range(a,b+1))
  if v: print(k,n,len(v),min(v),sum(len(lines[i-1]) for i in v))
else:
 for spec in sys.argv[1:]:read(spec)
 todo.write_text(json.dumps(readings,indent=1))
