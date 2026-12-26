# (2005),(2009)-(2011) and CubicWalk numbers, recomputed from the text
from fractions import Fraction as F
from math import exp
def pw(a,b,n):  # power sums of the roots of 1-a x+b x^2
    s=[2,a]
    for _ in range(n-1): s.append(a*s[-1]-b*s[-2])
    return s
def traces(eigs,q,VE,n):
    out=[0]*(n+1)
    for a,m in eigs:
        s=pw(a,q,n)
        for j in range(1,n+1): out[j]+=m*s[j]
    for j in range(1,n+1): out[j]+=VE*(1+(-1)**j)
    return out
def inv2(tr,n):
    c=[1]
    for k in range(1,n+1):
        s=sum(2*tr[i]*c[k-i] for i in range(1,k+1)); assert s%k==0; c.append(s//k)
    return c
N=40
t0=traces([(6,1),(3,6),(0,12),(-3,8)],5,54,N); t1=traces([(5,2),(2,9),(-1,12),(-4,4)],5,54,N)
print("Tr N^j/(2j), 3D:",[str(F(t0[j],2*j)) for j in range(1,10)])
t2=traces([(4,1),(1,4),(-2,4)],3,9,N); print("Tr N^j/(2j), 2D:",[str(F(t2[j],2*j)) for j in range(1,10)])
c0,c1,c2=inv2(t0,N),inv2(t1,N),inv2(t2,N)
dk=[F(a+3*b,4) for a,b in zip(c0,c1)]
print("d_k:",{k:str(dk[k]) for k in (4,6,8,10,12,14,16,18,20)})
q,u=0.04261,0.2064
y=q
print("3D tail l>=6 at y:",sum(c0[l]*y**l for l in range(6,N+1)),"(<8.2e-5)  2D:",sum(c2[l]*y**l for l in range(6,N+1)),"(<4.07e-6)")
print("2D with n_e^2:",sum(c2[l]*y**l*l*l/54 for l in range(6,N+1)),"(<3e-6)")
z=0.0354; print("3D even tail l>=10 at z:",sum(c0[l]*z**l for l in range(10,N+1)),"(<3.6e-8)")
A=1.307; Y=A*q
def tau(y): return 4.01*(27*y**3+81*y**4+324*y**5+1148*y**6+5508*y**7+26366*y**8+108405*y**9+81*5**8*y**10/(10*(1-5*y)))
box=[0,0,1,3,4,6,9,11,14,18,19,21,24,26,29,33,36,40,45,47,50,54,57,61,66,70,75,81]
tot=0
for k in range(12,60,2):
    best=0
    for v in range(4,28):
        m=box[v] if k<=20 else 3*v
        if m<k or v>k: continue
        e=tau(Y)+A*((Y-2*Y*Y)*(m-k)+5*Y*Y*(6*v-2*k)/(2*(1-5*Y)))
        W=(4/3)**(k-v)*(1.00011**(27-v)*1.00171**v*1.008**(k-v))**2*exp(2*e)
        best=max(best,W)
    if k<=N:
        tot+=float(dk[k])*best*q**k
    if k<=24: print(k,"B_k",round(best,3),"term",float(dk[k])*best*q**k)
print("sum k>=12 (exact v range, up to k=%d)"%N,tot,"(<6.7e-8)")
