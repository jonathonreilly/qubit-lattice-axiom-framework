from pathlib import Path
import re,itertools as it
D=Path(__file__).resolve().parent
jets=(D/'WardJets.lean').read_text()
pair=list(it.combinations_with_replacement(range(1,7),2))
tab={}
for L in jets.splitlines():
 if L.startswith('def q') and re.match(r'^def q[03]z',L):
  name=L.split()[1]
  v,j=re.match(r'q([03])z(\d+)',name).groups()
  assert f'qok {v} {pair[int(j)]} {name} = true' in jets
  tab[name]=L
n=0;rows=0;files=0
for p in sorted(D.glob('WardRank*.lean')):
 s=p.read_text()
 files+=1
 for L in s.splitlines():
  if re.match(r'^def q[03]z',L):
   n+=1
   assert L==tab[L.split()[1]],p
  if L.startswith('theorem component') and 'ward ' in L:
   x=y=None
   pos=re.findall(r'\(\d+, \d+\)',L)
   v=re.findall(r'q([03])z(\d+)',L)
   assert len(pos)==4 and len(v)==2 and v[0][0]==v[1][0]
   assert pos[:2]==pos[2:]==[str(pair[int(j)]) for _,j in v],p
   rows+=1
 assert len(re.findall('^def row',s,re.M))==len(re.findall('^theorem inverse',s,re.M))==len(re.findall('^theorem component',s,re.M))
print('Verified definitions',n,'of',len(tab),'possible charges in',files,'files and',rows,'clean row links')
