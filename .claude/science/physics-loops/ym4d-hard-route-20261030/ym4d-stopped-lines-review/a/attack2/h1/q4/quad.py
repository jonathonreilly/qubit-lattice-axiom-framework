# Gauss rules for weight y^2 on [0,1]; F = sum_i c_i f(s_i), s_i = b sqrt(y_i), c_i = w_i b/(2 y_i^{5/2})
from math import sqrt
def mom(k): return 1/(k+3)
def rule(n):
    # orthogonal polynomial by Gram-Schmidt on monomials
    P=[[1.0]]
    def ip(a,b): return sum(x*y*mom(i+j) for i,x in enumerate(a) for j,y in enumerate(b))
    for k in range(1,n+1):
        p=[0.0]*k+[1.0]
        for q in P:
            c=ip(p,q)/ip(q,q); p=[p[i]-(c*q[i] if i<len(q) else 0) for i in range(len(p))]
        P.append(p)
    p=P[n]; ev=lambda x: sum(c*x**i for i,c in enumerate(p))
    roots=[];N=3989
    for i in range(N):
        a,b=i/N,(i+1)/N
        if ev(a)*ev(b)<0:
            for _ in range(100):
                m=(a+b)/2
                if ev(a)*ev(m)<=0:b=m
                else:a=m
            roots.append((a+b)/2)
    # weights by solving moments
    A=[[r**k for r in roots]+[mom(k)] for k in range(n)]
    for i in range(n):
        j=max(range(i,n),key=lambda q:abs(A[q][i])); A[i],A[j]=A[j],A[i]
        A[i]=[x/A[i][i] for x in A[i]]
        for q in range(n):
            if q!=i: A[q]=[x-A[q][i]*y for x,y in zip(A[q],A[i])]
    return roots,[A[i][n] for i in range(n)]
def nodes(b,n):
    y,w=rule(n); return [(b*sqrt(a),q*b/(2*a**2.5)) for a,q in zip(y,w)]
if __name__=='__main__':
    for n in (1,2,3):
        for s,c in nodes(0.85,n): print(n,'%.8f %.6f'%(s,c))
    # test on s^5, s^7, s^9, s^11
    for p in (5,7,9,11,13): print(p,[sum(c*s**p for s,c in nodes(.85,n))/(.85**(p+1)/(p+1)) for n in (1,2,3)])
