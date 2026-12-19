from pathlib import Path
import sys,re,hashlib,ast
S=Path(__file__).resolve().parent
L=Path(sys.argv[1])
names=['RTrial']+['Qheat%02d'%i for i in range(16)]+['QheatMean']
def get(n):return (S/(n+'.lean')).read_text()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def compilation(names,pack=False):
 sectors={}; headers=[]; lines=[]
 pre=get('QheatMean').split('def roots :')[0]
 assert (L/'ym4d-walk45-lean'/'Board.lean').read_text().splitlines()[2] in pre
 for i,n in enumerate(names):
  c=get(n)
  k=(S/(n+'.log')).read_text().splitlines()
  assert sha(S/(n+'.lean'))==k[1].split()[0]
  assert 'version 4.36.0' in k[2]
  mem,a,b,d=re.findall(r'[\d.]+',k[0])
  assert int(mem)>=40 and max(map(float,[a,b,d]))<20
  assert not (S/(n+'.err')).read_text()
  assert '#print axioms' in c
  t=re.findall(r'^theorem (\w+)',c,re.M)
  assert t==re.findall(r'^#print axioms (\w+)',c,re.M)
  assert len(k)==len(t)+3
  for th,ln in zip(t,k[3:]):
   assert re.fullmatch(r"'.*\."+th+r"' (does not depend on any axioms|depends on axioms: \[[\w., ]+\])",ln) and 'sorry' not in ln
  headers.append('| '+n+' | '+mem+' | '+' '.join([a,b,d])+' | '+str(len(t))+' |')
  lines+=k[3:]
  if pack:
   assert c.startswith(pre)
   if n!='QheatMean':
    terms=re.findall(r'^theorem sector(\d+) : seq (\d+) = (\d+) := by decide \+kernel$',c,re.M)
    assert len(terms)==len(t)
    for a,b,v in terms:
     assert a==b and int(a) not in sectors
     sectors[int(a)]=int(v)
 if pack:
  roots=ast.literal_eval(re.search(r'^def roots : List Nat := (.*)',get('QheatMean'),re.M).group(1))
  assert len(sectors)==len(roots)==256 and all(sectors[i]==v for i,v in enumerate(roots))
  assert get('QheatMean').split('def total : List Nat := ')[1].split('\n')[0]==get('PivotLookup').split('def residue : Array Nat := #')[1].split('\n')[0]
 else:
  assert (L/'ym4d-walk45-lean'/'Basis.lean').read_text().splitlines()[9] in get('ResidueSix')
  assert get('ResidueSix').split('def shortWords')[0]==pre.split('def tag')[0]
  tables=[l for l in get('PivotLookup').splitlines() if l.startswith(('def table','def co :=','def cp :='))]
  assert len(tables)==7 and all(l in get('PivotMass') for l in tables)
  def definitions(p):
   return dict(re.findall(r'^def (\w+) (.*)$',get(p),re.M))
  shared={}
  for n in names:
   for a,l in definitions(n).items():
    if a in ['q','r','y','z']:continue
    if a in shared:assert shared[a]==l,(n,a,l,shared[a])
    shared[a]=l
  assert get('PivotMass').split('def Us')[1].split('def sumI')[0]==get('PivotEndpoint').split('def Us')[1].split('def t0')[0]
  assert get('PivotEndpoint').split('theorem interval')[0]==get('AbsorbPrice').split('def v :')[0]
 print('| File stem | Free % | Three loads | Theorems |')
 print('|---|---:|---|---:|')
 print('\n'.join(headers))
 print('\n'+chr(96)*3+'text')
 print('\n'.join(lines))
 print(chr(96)*3)
if __name__=='__main__':
 if len(sys.argv)==2:compilation(names,True)
 else:compilation(sys.argv[2:])
