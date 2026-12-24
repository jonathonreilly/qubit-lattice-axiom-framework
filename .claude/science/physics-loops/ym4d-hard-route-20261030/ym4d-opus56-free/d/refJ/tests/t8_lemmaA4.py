# Lemma A.4 on cycles, exact by O(4) harmonics.
# cycle: bond (x,y) coupling J1, arc y..z (effective kernel), bond (z,w) coupling J3, arc w..x.
# kernel e^{J cos} = sum_j (j+1) a_j(J) chi_j ; a_j(J) = 2 I_{j+1}(J)/J
import math, random
def I(n,x):
    s=0.0; t=(x/2)**n/math.factorial(n); k=0
    while True:
        s+=t; k+=1; t*=(x*x/4)/(k*(k+n))
        if t<1e-18*s: return s
JM=40
def a(J):
    if J==0: return [1.0]+[0.0]*JM
    return [2*I(j+1,J)/J for j in range(JM+1)]
def mul(*v):
    r=[1.0]*(JM+1)
    for u in v: r=[x*y for x,y in zip(r,u)]
    return r
def Z(v): return sum((j+1)**2*v[j] for j in range(JM+1))
def dot(A,B):  # integral K_A K_B cos
    return 0.5*sum((j+1)*(j+2)*(A[j]*B[j+1]+A[j+1]*B[j]) for j in range(JM))
def ins(J):   # kernel e^{J cos} cos : coefficients c_j with K=sum (j+1)c_j chi_j
    b=a(J); r=[]
    for j in range(JM):
        lo = j*b[j-1] if j>0 else 0.0
        r.append(0.5*(lo+(j+2)*b[j+1])/(j+1))
    return r+[0.0]
random.seed(5)
worst=0; worstlow=0; sgn=set()
for tr in range(4000):
    J1=random.choice([0,0.1,1,3,8])*random.random()*1.5
    J3=random.choice([0,0.1,1,3,8])*random.random()*1.5
    n2=random.randint(1,4); n4=random.randint(1,4)
    s2=[random.random()*random.choice([0.2,2,8]) for _ in range(n2)]
    s4=[random.random()*random.choice([0.2,2,8]) for _ in range(n4)]
    A2=mul(*[a(J) for J in s2]); A4=mul(*[a(J) for J in s4])
    A1=a(J1); A3=a(J3); I1=ins(J1); I3=ins(J3)
    z=Z(mul(A1,A2,A3,A4))
    e13=Z(mul(I1,A2,I3,A4))/z; e1=Z(mul(I1,A2,A3,A4))/z; e3=Z(mul(A1,A2,I3,A4))/z
    cov=e13-e1*e3
    # points x -J1- y -A2- z -J3- w -A4- x
    yz=dot(A2,mul(A1,A3,A4))/z; xz=dot(mul(A1,A2),mul(A3,A4))/z
    yw=dot(mul(A2,A3),mul(A1,A4))/z; xw=dot(A4,mul(A1,A2,A3))/z
    g=max(yz,xz,yw,xw)/4
    if g>0:
        worst=max(worst,cov/(8*g*g)); worstlow=min(worstlow,cov/(24*g*g))
print("max cov/(8g^2) =",worst," (lemma: <=1);  min cov/(24 g^2) =",worstlow," (lemma: >=-1)")
# brute check of insertion formula by quadrature for a triangle
def quad(J):
    n=2000; s=0;sc=0
    for k in range(n):
        t=(k+.5)*math.pi/n; w=2/math.pi*math.sin(t)**2*math.pi/n
        s+=w*math.exp(J*math.cos(t)); sc+=w*math.exp(J*math.cos(t))*math.cos(t)
    return s,sc
print(quad(1.7),(a(1.7)[0],ins(1.7)[0]))
