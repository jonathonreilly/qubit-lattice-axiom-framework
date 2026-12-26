# independent evaluation of the tail (2009)-(2011)
import math
box=[0]
# maximal number of internal links of v vertices of K3xK3xK3: initial segments of the lexicographic order (Lindsey), checked against the slice recursion
def edges(v):
    S=[(i%3,(i//3)%3,i//9) for i in range(v)]; return sum(1 for a in range(v) for b in range(a) if sum(x!=y for x,y in zip(S[a],S[b]))==1)
box=[edges(v) for v in range(28)]; print("box",box)
line=[0,0,1,3]
def rec(l,n):
    out=[0]*(3*n+1)
    for i in range(n+1):
        for j in range(i+1):
            for k in range(j+1): out[i+j+k]=max(out[i+j+k],l[i]+l[j]+l[k]+j+2*k)
    return out
pl=rec(line,3); bx=rec(pl,9); print("recursive upper bound equal to it:",bx==box)
R=4.01;q=.04261;A=1.307;y=A*q
tau=R*(27*y**3+81*y**4+324*y**5+1148*y**6+5508*y**7+26366*y**8+108405*y**9+81*5**8*y**10/(10*(1-5*y)))
def e(k,v): return tau+A*((y-2*y*y)*(box[v]-k)+5*y*y*(6*v-2*k)/(2*(1-5*y)))
def Bk(k): return max((4/3)**(k-v)*(1.00011**(27-v)*1.00171**v*1.008**(k-v))**2*math.exp(2*e(k,v)) for v in range(1,min(k,27)+1) if box[v]>=k)
d={12:78234957,14:2037721860,16:52705291005,18:1395215107416,20:36979926365934}
tot=0
for k in d: 
    b=Bk(k); tot+=d[k]*q**k*b; print("k",k,"B_k=%.3f"%b,"term %.4e"%(d[k]*q**k*b))
print("sum through 20: %.4e (claimed <6.5e-8)"%tot)
print("tau=%.6f"%tau,"  M:",A*(y-2*y*y+5*y*y/(1-5*y)),"<.093")
# k>=22
def zc(x): return 1/((1-x*x)**108*(1-6*x+5*x*x)**2*(1-3*x+5*x*x)**12*(1+5*x*x)**24*(1+3*x+5*x*x)**16)
print("tail k>=22: %.3e (claimed <2e-9)"%(1.16*(1.46*q/.18)**22*zc(.18)), " 1.00171^54 e^.046=",1.00171**54*math.exp(.046)," e^{4M}=",math.exp(4*.093))
