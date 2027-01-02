from smallflips import *
d=defaultdict(list)
for t,m in paths(root,3):d[t[-1]].append((word(t),t,m))
def mask(t):
 return ''.join('%s%+d'%(sym(u,v),next((b-a for a,b in zip(u[0],v[0]) if a!=b),0))for u,v in zip(t,t[1:]))
for v,o in d.items():
 if len(o)>1 and next((j for j in v[0] if j!=0),1)>0:
  print(v,'  ',','.join('%s %s'%(r,mask(t))for r,t,m in o),'XOR',tuple(len(m^g) for (r,t,m),(s,u,g) in itertools.combinations(o,2)))
print(Counter(tuple(sorted(r for r,t,m in o)) for v,o in d.items()))
