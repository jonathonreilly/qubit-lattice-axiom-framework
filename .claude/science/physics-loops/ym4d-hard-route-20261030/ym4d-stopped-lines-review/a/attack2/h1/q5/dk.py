# coefficients of D(x) = (1/4) det(I-xN)^-2 + (3/4) det(I-xN_sigma)^-2 (one negative direction), even degrees, and the caps B_k of (2011)
from fractions import Fraction
from math import exp,comb
K=24
def series(eigs):                       # eigs: list (lambda, mult); det = (1-x^2)^54 prod (1-l x+5x^2)^mult
    # log det^-2 = 2*sum_n x^n/n Tr N^n ; Tr N^n = 54*(1+(-1)^n) + sum mult*(a^n+b^n), a+b=l, ab=5
    p={l:[2,l] for l,_ in eigs}
    for l in p:
        for n in range(2,K+1): p[l].append(l*p[l][-1]-5*p[l][-2])
    tr=[None]+[54*(1+(-1)**n)+sum(m*p[l][n] for l,m in eigs) for n in range(1,K+1)]
    c=[1]
    for n in range(1,K+1):
        s=2*sum(tr[i]*c[n-i] for i in range(1,n+1)); assert s%n==0; c.append(s//n)
    return tr,c
tr,c0=series([(6-3*j,comb(3,j)*2**j) for j in range(4)])
tr1,c1=series([(5,2),(2,9),(-1,12),(-4,4)])
print("Tr N^j/(2j), j=3..9:",[Fraction(tr[j],2*j) for j in range(3,10)])
d={k:Fraction(c0[k]+3*c1[k],4) for k in range(0,K+1,2)}
print("d_k:",{k:str(v) for k,v in d.items()})
# maximal number of internal edges on v vertices of K3^3 (Lindsey: initial segments in lexicographic order are optimal)
def dig(i): return (i%3,i//3%3,i//9)
adj=lambda i,j: sum(a!=b for a,b in zip(dig(i),dig(j)))==1
m=[0]
for v in range(1,28): m.append(m[-1]+sum(adj(v-1,j) for j in range(v-1)))
print("m(v) =",m)
q=0.04261;R=4.01;A=1.307;y=A*q
tau=R*(27*y**3+81*y**4+324*y**5+1148*y**6+5508*y**7+26366*y**8+108405*y**9+81*5**8*y**10/(10*(1-5*y)))
print("tau at A=1.307:",tau)
def B(k):
    best=(0,None)
    for v in range(1,28):
        if v>k or m[v]<k or 2*k>6*v: continue
        b0=6*v-2*k; e=tau+A*((y-2*y*y)*(m[v]-k)+5*y*y*b0/(2*(1-5*y)))
        f=1.00011**(27-v)*1.00171**v*1.008**(k-v)
        val=(4/3)**(k-v)*f*f*exp(2*e)
        best=max(best,(val,v))
    return best
tot=0
for k,Bp in ((12,21),(14,39),(16,92),(18,285),(20,530)):
    b=B(k); tot+=Bp*float(d[k])*q**k; print(k,"d_k",d[k],"my cap",b,"printed cap",Bp,"term",Bp*float(d[k])*q**k)
print("sum 12..20 with printed caps:",tot)
