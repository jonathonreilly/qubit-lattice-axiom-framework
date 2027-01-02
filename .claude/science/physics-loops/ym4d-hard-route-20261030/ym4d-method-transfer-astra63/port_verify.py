from port_flow import *
import re, pathlib
text=pathlib.Path(__file__).with_name('PortPacket.lean').read_text()
w,f=[list(map(int,s.replace(']','').split(','))) for s in re.findall(r'Array Nat := #\[(.*)\]',text)]
p,q,d=11,50,10**12
den=(q*q+p*p)*q*q*d
def off(i,a,m):
 return i-i//4**a%4*4**a+(i//4**a+m)%4*4**a
def code(i,a,b,e):return i+64*(e+2*((b+2-a)%3+2*a))
def base(i):
 r=i%64
 e=i//64%2
 a=i//256
 b=(a+i//128%2+1)%3
 c=3-a-b
 s=off(r,b,3*e)
 return r,a,b,c,e,s
def links(i):
 r,a,b,c,e,s=base(i)
 return [code(r,a,c,0),code(r,a,c,1),code(s,b,a,0),code(off(s,a,1),b,a,1)]
def twoW(r,a,m):return w[r]+w[off(r,a,m)]
def pair(i):
 r,a,b,c,e,s=base(i)
 def path(same,z):return max(0,(q*q-p*p)*(same*q*q*d+p*p*z)-(i==0)*den)
 t=path(a==0 and r==0,twoW(r,a,1)+twoW(off(r,0,3),a,1))
 u=path(c==2 and s==0,twoW(s,c,3)+twoW(off(s,2,1),c,3))
 return t*u
def edge(i):
 r,a,b,c,e,s=base(i)
 x=2*np.array([r%4,r//4%4,r//16])
 x[a]+=1
 y=x.copy()
 y[b]+=1-2*e
 return frozenset((tuple(x%8),tuple(y%8)))
ix=[ids[edge(i)] for i in range(768)]
H,R,T=init(p/q)
D=R*T
A=D-(p/q)**2*G
f2=[int(np.ceil(d*x))+200 for x in (A[ix[0]]@H)[ix]]
print('error',max(abs(x-y) for x,y in zip(f,f2)))
for g in [f,f2]:
 hits=[]
 for i in range(768):
  z=pair(i)
  if abs(D[ix[0],ix[i]]-z/den**2)>2.e-10:print('error pair',i);break
  if not all(G[ix[i],ix[j]]==1 for j in links(i)):print('error adj',i);break
  v=den**2*p**2//q**2 if i in links(0) else 0
  dif=((q*q+3*p*p)*g[i]*den**2-(q*q-p*p)*max(0,z-v)*d-sum(g[j] for j in links(i))*p*q*den**2)/den**2
  if dif<0:hits.append([i,dif])
 print('fail',len(hits),hits[:2])
print('norm',np.linalg.norm(f2)/d)
