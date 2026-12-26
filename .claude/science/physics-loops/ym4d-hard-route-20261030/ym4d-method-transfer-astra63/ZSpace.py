from ZilchRep import *
Pall=list(it.permutations(range(3)))
def tosign(p):return int(E[p])
def repC(i):
 return pair[i]
def orbit(i,j,k,z=0):
 a=zi[i] if z else pair[i]; b=pair[j]; c=divmod(k,3)
 ids=([h-1 for h in a if h] if z else list(a))+list(b)+list(c)
 s=len(ids)%2
 if any(sum(y%3==d for y in ids)%2!=s for d in range(3)):return set()
 orb=set()
 def ps(l):return tuple(sorted(p[t%3]+3*(t//3) for t in l))
 def flip(l):return tuple(sorted((t+3)%6 for t in l))
 for p in Pall:
  sg=tosign(p)**s
  aa=tuple(sorted(0 if not h else p[h-1]+1 for h in a)) if z else ps(a)
  bb=ps(b);cc=tuple(p[t] for t in c)
  def add(a,b,c,u):
   orb.add(((zi.index(a) if z else pair.index(a),pair.index(b),3*c[0]+c[1]),u))
   if not z:orb.add(((pair.index(b),pair.index(a),3*c[0]+c[1]),u))
  add(aa,bb,cc,sg)
  add(aa if z else flip(aa),flip(bb),cc[::-1],(1 if z and s==0 else -1)*sg)
 return orb
def basis(z=0):
 L= {}
 idxs={}
 SS=(nz if z else nc,nc,9)
 for ii in np.ndindex(SS):
  orb=orbit(*ii,z)
  if not orb:continue
  m=min(orb)[0]
  if (m,-1) in orb and (m,1) in orb:continue
  sg=1 if (m,1) in orb else -1
  if m not in L:L[m]=np.zeros(SS)
  L[m][ii]=sg
 return L
if __name__=='__main__':
 for z in [0,1]:
  L=basis(z)
  U=[k for k in L if (not z and k[0] in dd) != (k[1] in dd)]
  A=[k for k in U if not z]+[k for k in L if z and k[1] not in dd]
  print(z,len(L),len(A))
  print(A)
  print([k for k in L if k not in A])
