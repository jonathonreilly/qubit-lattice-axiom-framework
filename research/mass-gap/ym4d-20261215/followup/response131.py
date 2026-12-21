"""Scalar calculation for RMJ131. Independent of the SU(2) relabelling test."""
from math import exp, log
def law(y, w, size, alpha):
    z = [r*exp(-size*alpha*v) for v, r in zip(y,w)]
    return [x/sum(z) for x in z], sum(z)
def moments(y,p):
    m = sum(a*b for a,b in zip(y,p))
    return m, sum(b*(a-m)**2 for a,b in zip(y,p))
for b in (2, 4, 8, 16):
    M=b*b
    y=[j/b for j in (-1,0,1)]
    w=[.12,.7,.18]
    rev=[p*exp(-M*x) for p,x in zip(w,y)][::-1]
    z0,z1=[law(y,w,M,t)[1] for t in (0,1)]
    signed=var=tv=wrong=0.
    N=10000
    for i in range(N):
        t=(i+.5)/N
        P,Z=law(y,w,M,t)
        Q,W=law(y,rev,M,t)
        a,s=moments(y,P)
        d,h=moments(y,Q)
        r,_=law(y,w,M,1-t)
        assert max(abs(x-o) for x,o in zip(Q,r[::-1]))<1.e-12
        u=sum((p-q)**2/(p+q) for p,q in zip(P,Q))
        assert (a-d)**2 <= u*(s+h+(a-d)**2/2)+1.e-14
        signed+=(a-d)/(2*N)
        wrong+=(Z*a-W*d)/(2*N)
        tv+=u/N
        var+=s/N
    assert abs(signed-log(z0/z1)/M)<2.e-8
    assert abs(wrong-signed)>1.e-4
    delta=moments(y,law(y,w,M,0)[0])[0]-moments(y,law(y,w,M,1)[0])[0]
    assert abs(var-delta/M)<2.e-8
    assert abs(signed) <= (var*tv)**.5+tv/b+2.e-8
print("RMJ131 normalized tilt, scalar variance, switch and perturbation passed")
