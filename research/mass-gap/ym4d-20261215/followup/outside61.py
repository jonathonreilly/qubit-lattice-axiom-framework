"""OA61. Rational interval proof for positive SU(2) heat times, plus diagnostics."""
from fractions import Fraction as F
from math import isqrt, sqrt, log, log1p, exp, tanh

Q=10**24

def powers(z,n,up):
    """Outward fixed-point bounds on Q*(z/Q)^(i^2-1) for i=1..n."""
    c=(Q-1) if up else 0
    z2=(z*z+c)//Q
    res=[0,Q]
    f=(z*z2+c)//Q
    for _ in range(2,n+1):
        res.append((res[-1]*f+c)//Q)
        f=(f*z2+c)//Q
    return res

def matrix_parts(z,n,up):
    """H_ij * Q^5 = a_i a_j (b_{i+j-1}-b_{|i-j|-1}), b_j=0 if j<1."""
    p=powers(z,2*n-1,up)
    a=[u*u for u in p[:n+1]]
    b=[0]*(2*n+1)
    for k in range(1,2*n): b[k]=b[k-2]+k*p[k]
    assert b[-1]==0
    return a,b

def check():
    hi=999001*Q//1000000
    count=0
    maxnum,maxden=0,1
    while hi>0:
        lo=max(0,hi-(Q-hi+999)//1000)
        n=isqrt((6*Q)//(Q-hi)+1)+1
        assert 4*(n*n-1)*(Q-hi)>24*Q and n<=78
        a,b=matrix_parts(hi,n,True)
        X=sum(a[i]**2*b[2*i-1] for i in range(1,n+1))+Q**5//100000
        a,b=matrix_parts(lo,n,False)
        Y=0
        for i in range(1,n+1):
            diag=a[i]**2*b[2*i-1]
            Y+=diag**2+2*a[i]**2*sum(
                (a[j]*(b[i+j-1]-b[i-j-1]))**2 for j in range(1,i))
        assert X*X*1000 < 1077*Y,(hi,lo,n,X*X/Y)
        if X*X*maxden>maxnum*Y:
            maxnum,maxden=X*X,Y
        count+=1
        hi=lo
    print('intervals',count,'largest outward ratio %.9f'%(maxnum/maxden))
    assert 10775*(1000**2+39**2)<10000*1039**2

def check_caps():
    # For b>1 the odd Gaussian ratio r solves (1+r)^2=4*b^2*r.
    s,t=F(295,10000),F(478,10000)
    for b,r in [(3,s),(F(12,5),t)]:
        assert (1+r)**2<4*b*b*r
    # p bounds for like and unlike widths, rounded strictly up.
    same,mixed=F(993,1000),F(972,1000)
    for k,p,v,c in [(1,F(11001,10000),F(998,1000),same),
                    (F(9,7),F(14144,10000),F(977,1000),mixed)]:
        assert 144*k*k<119*p*p
        assert (4*p)**3>v**4*(1+p)**6
        assert v>c and (v-c)**2*2500>1-v*v
        assert (c-t)**2>2500*t*t*(1-v*v)
    assert 4*(t/mixed**2)**8/s**2<F(1,4)
    w=F(193,100)
    ks=s*(17/same**2+8*w/mixed**2)
    kt=t*(10/(w*mixed**2)+15/same**2)
    assert max(ks,kt)<F(992,1000)
    print('weighted cap sums %.9f %.9f'%(ks,kt))

if __name__=='__main__':
    check()
    check_caps()
    print('Gaussian radial ratio %.10f'%((3-sqrt(8))**2))
    for M in [8,64,192]:
        def defect(x): return 2*log1p(x)-log1p(x*x)
        print('M=%d suppressed=%.8g collapsing=%.8g oscillator=%.8g'%(
            M,defect(.039**M),defect(exp(-1/M)),-log(tanh(.25))))
