from inventory import *
import json
t=A/'lean'
c=t/'ComparatorChallenges'
paths={str(p.relative_to(t))[:-5].replace('/','.'):p for p in (t/'OAI').rglob('*.lean')}
family={m:m.split('.')[2] for m in paths}
imports={}; absent=Counter(); fanout=Counter()
anns=defaultdict(list)
definition=re.compile(r'^\s*(?:@\[[^\]]+\]\s*)?(?:(?:noncomputable|private|public|protected|unsafe|local)\s+)*(theorem|lemma|axiom|opaque|def|structure|class|abbrev|inductive)\s+(\S+)',re.M)
rimp=re.compile(r'^\s*(?:(?:public|meta|private|all)\s+)*import\s+(?:all\s+)?(OAI(?:\.[^\s/-]+)+)',re.M)
skip=re.compile(r'/-.*?-/|--[^\n]*',re.S)
top_info=Counter();inds=defaultdict(list)
with (S/'lean_flags.tsv').open('w') as iv,(S/'lean_imports.tsv').open('w') as io,(S/'lean_defs.tsv').open('w') as idef:
 for m,p in sorted(paths.items()):
  s=p.read_text()
  ss=skip.sub(lambda z:'\n'*z.group().count('\n'),s)
  targets=set(rimp.findall(ss))
  imports[m]=targets&paths.keys()
  absent.update(targets-paths.keys())
  fanout.update(imports[m])
  for a in sorted(imports[m]):print(m,a,sep='\t',file=io)
  for i,l in enumerate(ss.splitlines(),1):
   if re.search(r'(?<!\w)(?:sorry|admit|axiom|native_decide|sorryAx)(?!\w)',l):
    print(m,i,l.strip()[:200],sep='\t',file=iv)
   d=definition.match(l)
   if d:
    k,n=d.groups();n=n.rstrip(':').partition('.{')[0]
    print(m,i,k,n,sep='\t',file=idef)
    top_info[family[m],k]+=1
    if k in ('theorem','lemma'):inds[n.split('.')[-1]].append((m,i,n))
def closure(m):
 seen=set(); todo=[m]
 while todo:
  n=todo.pop()
  if n not in seen and n in paths:
   seen.add(n);todo.extend(imports[n])
 return seen
def names(k):return sorted(set(re.findall(r'ComparatorChallenges/(\S+?\.lean)#',(S.parent/'dl'/k/(k+'.md')).read_text())))
covered={}; allcover=set(); named=set(); nc=Counter()
with (S/'lean_targets.tsv').open('w') as out,(S/'lean_hooks.tsv').open('w') as hooks:
 for k in ['382','383','384']:
  for f in names(k):
   j=c/f.replace('.lean','.json')
   d=json.loads(j.read_text());named.add(j.stem)
   assert d['challenge_module'].split('.')[-1]==j.stem
   m=d['solution_module']
   ns=closure(m);covered[j.stem]=ns
   allcover.update(ns)
   nc[k,'challenge']+=1;nc[k,'names']+=len(d['theorem_names'])
   print(k,f,m,len(ns),len(d['theorem_names']),len(d['definition_names']),','.join(sorted(d['permitted_axioms'])),sep='\t',file=out)
   for name in d['theorem_names']:
    leaf=name.split('.')[-1]
    hits=[(mj,i,n) for mj,i,n in inds[leaf] if mj in ns]
    print(f,name,' | '.join(f'{mj}:{i}:{n}' for mj,i,n in hits),sep='\t',file=hooks)
extra=[]
for p in sorted(c.glob('*.json')):
 if p.stem in named:continue
 d=json.loads(p.read_text())
 if d.get('solution_module','') in paths:extra.append(p.stem)
print('Extra solution root JSON',extra)
print('Unmatched OAI imports',sum(absent.values()),list(absent)[:8])
import subprocess,os
trees=subprocess.check_output(['git','-C',str(A),'ls-tree','-r','--name-only','HEAD','lean/OAI'],env=dict(os.environ, GIT_NO_LAZY_FETCH='1')).decode().splitlines()
with (S/'lean_outside.tsv').open('w') as of:
 g={x[len('lean/'):-5].replace('/','.') for x in trees if x.endswith('.lean')}
 for m,count in sorted(absent.items()):print(m,count,'in tree' if m in g else 'no match',sep='\t',file=of)
 print('unique unmatched',len(absent),'in git',len(set(absent)&g))
print('Counts',sorted(nc.items()))
print('reachable',len(allcover),'of',len(paths))
print('unreached by family',Counter(family[m] for m in paths if m not in allcover))
print('declarations (approx)',sorted(top_info.items()))
for k in sorted(set(family.values())):
 print('modules',k,Counter(m.split('.')[3] for m in paths if family[m]==k).most_common(16))
print('imports across families',Counter((family[m],family[d]) for m in imports for d in imports[m] if family[m]!=family[d]))
with (S/'lean_intersections.tsv').open('w') as out:
 for x in sorted(covered):
  for y in sorted(covered):
   if x<y:print(x,y,len(covered[x]&covered[y]),sep='\t',file=out)
with (S/'lean_branches.tsv').open('w') as ob:
 for name,cl in covered.items():
  for branch,count in Counter('.'.join(m.split('.')[2:4]) for m in cl).most_common():print(name,branch,count,sep='\t',file=ob)
with (S/'alpoge_selected.tsv').open('w') as out:
 for p in sorted((B/'dl/statements_only').glob('*.lean')):
  end=[(i,l) for i,l in enumerate(p.read_text().splitlines(),1) if l.startswith('theorem ')]
  assert len(end)==1 and end[0][1]=='theorem statement : Statement := sorry'
  print(p.name,*end[0],sep='\t',file=out)
