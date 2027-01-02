from fractions import Fraction as Q
from math import factorial,comb
def emin(x,n=18):return 1/sum(x**j/factorial(j) for j in range(n+1))
def emax(x,n=18):return 1/(1/emin(x,n)+(x**(n+1)/factorial(n+1))/(1-x/(n+2)))
def verify(z=Q('6.815'),P=Q('6.81'),N=120,adj=Q('.3'),degree=12,verbose=False):
    def E(x):return Q(int(emin(x)*10**9)+1,10**9)
    g=Q(4,7)
    c=[E(z*r) for r in (g,1-g,1)]
    def resp(k,i,eps):
        f=g+k*Q(eps,14)
        t=Q(i,3);v=t+Q(1,3)
        A=z-P*k*t/(1+k)+adj*P*t*(1-t)*k*k
        D=P/3/(1+k)+adj*P*(t*(1-t)-v*(1-v))*k
        B=A-k*D;H=(1+k)*A
        def upper(n,Y):
            u=(g,1-g,1)[n]*z-Y
            return c[n]*(1+u+Q(3,5)*u*u)
        return (1+k)**3*(2*f*D*(1+Q(97,200)*k*D*f)-(2+upper(0,f*A))
            -f*(A+D)*(upper(1,B-f*A)+upper(1,H-f*A)+upper(2,B)+upper(2,H)))
    # write as sum lam_j * x^j (1-x)^(d-j), x=k*N; interpolate using finite differences
    def coeff(i,eps):
        d=degree
        vals=[resp(Q(s,d*N),i,eps) for s in range(d+2)]
        mon=[Q(0)]*(d+1);poly=[Q(1)]
        for n in range(d+1):
            for j,t in enumerate(poly):mon[j]+=vals[0]*t/factorial(n)
            vals=[b-a for a,b in zip(vals,vals[1:])]
            poly=[d*x-n*y for x,y in zip([0]+poly,poly+[0])]
        assert vals[0]==0,vals
        return [sum(mon[t]*comb(d-t,j-t) for t in range(j+1)) for j in range(d+1)]
    a=[coeff(i,e) for i in range(3) for e in (-3,11)]
    m=[min(x/comb(degree,j) for j,x in enumerate(seq)) for seq in a]
    if verbose:print(*(float(x) for x in [z,P,N,adj]),'margin',*[round(float(x),7) for x in m], c)
    return min(m),a,c
if __name__=='__main__':
    for z,P in [(Q('6.815'),Q('6.81')),(Q('6.816'),Q('6.805')),(Q('6.86'),Q('6.85'))]:
        for n in [24,36,60,80,100,120,150,200,500]:
            verify(z,P,n,verbose=True)
