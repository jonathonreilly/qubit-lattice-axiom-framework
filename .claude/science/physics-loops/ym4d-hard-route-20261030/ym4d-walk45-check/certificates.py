"""Exact endpoint tests and a global optimum bracket, from independently built prices.

Usage: python3 certificates.py SCRATCH. For printed bounds we round outwards.
"""
from fractions import Fraction as F
import json
from pathlib import Path
import re
import sys


def bessel(beta):
    """q_j=I_(j+1)/I_j; the recurrence is decreasing in q_(j+1)."""
    low, high = F(0), beta/34  # j=16, positive Bessel series
    for j in range(15,0,-1):
        low, high = beta/(2*(j+1)+beta*high), beta/(2*(j+1)+beta*low)
    return low, high


def minus_exp(z):
    """Bound exp(-z) by reciprocation of a positive series with geometric tail."""
    assert 0<=z<1
    term = partial = F(1)
    for j in range(1,15):
        term = term*z/j
        partial += term
    upper = partial + (term*z/15)/(1-z/16)
    return 1/upper, 1/partial


def integer_bounds(q, scale):
    return q.numerator*scale//q.denominator, -((-q.numerator*scale)//q.denominator)


def display(q, digits=15):
    p = integer_bounds(q,10**digits)[0]
    return f'{p//10**digits}.{p%10**digits:0{digits}d}'


def rho_at(beta):
    return F(2,3)*(1+beta**2/24)


def kappa(rho):
    return 2+F(7,10)*(1+rho)


def prices(data, r, x, rho):
    """Return the values and the Euler derivative E P = x dP/dx."""
    w = 25*x*x
    alpha = 1-3*(1-rho)/625
    denom = 1-alpha*w**3
    assert denom>0
    T = (1+w+w*w)/denom
    ET = (2*w+4*w*w+6*alpha*w**3*T)/denom
    def poly(coeff):
        terms = [(n,c*x**n) for n,c in coeff.items()]
        return sum(v for n,v in terms), sum(n*v for n,v in terms)
    def with_tail(coeff, n, d):
        val, deriv = poly(coeff)
        return val+d*x**n*T, deriv+d*x**n*(n*T+ET)
    s, es = with_tail(data['S'],24,data['DS'])
    z, ez = with_tail(data['Z'],2*r,data['DZ'])
    h, eh = with_tail(data['HC'],2*r,data['DH'])
    short, eshort = max(poly({2*j:2*c for j,c in enumerate(v,1)}) for v in data['V'])
    h += short
    eh += eshort
    u, eu = s-48*x**6, es-288*x**6
    free = 1-2*u
    assert 0<free<1
    p = z+u*h/free
    ep = ez+eu*h/free**2+u*eh/free
    return dict(S=s, Z=z, H=h, T=T, U=u, P=p, EP=ep)


def check_record(data, filename, r, beta, x, c, rho):
    pr = prices(data,r,x,rho)
    assert rho>=rho_at(beta)
    assert c-x**14>pr['P'] and 2*pr['U']<1
    lo,hi = bessel(beta)
    exlo,exhi = (x*y for y in minus_exp(kappa(rho)*c))
    assert hi<exlo
    text = (Path(__file__).resolve().parents[1]/'ym4d-walk45'/filename).read_text()
    columns = re.findall(r'^  ([TSZHUP]) = ([0-9.]+)$',text,re.M)
    assert {name for name,_ in columns}=={'T','S','Z','H','U','P'}
    for name, number in columns:
        assert abs(pr[name]-F(number))<F(1,2*10**10)
    shown_r,shown_exp = map(F,re.search(r'r_upper\(beta\) = ([0-9.]+).*?>= ([0-9.]+)',text).groups())
    assert max(abs(shown_r-lo),abs(shown_r-hi),abs(shown_exp-exlo),abs(shown_exp-exhi))<F(1,2*10**12)
    # Compare printed one-sided decimals to rigorous two-sided enclosures.
    assert not (lo<=shown_r<hi or exlo<shown_exp<=exhi)
    print(filename, 'T,S,Z,H,U,P floors at 1e12',
          *(integer_bounds(pr[key],10**12)[0] for key in ('T','S','Z','H','U','P')))
    print('  at 1e15: r upper',integer_bounds(hi,10**15)[1],
          'x exp lower',integer_bounds(exlo,10**15)[0],
          'fugacity margin lower',integer_bounds(exlo-hi,10**15)[0],
          'c-b-P lower',integer_bounds(c-x**14-pr['P'],10**15)[0])
    print('  displayed one-sided decimals: r upper',shown_r>=hi,'x exp lower',shown_exp<=exlo,
          'true x exp at 1e15',integer_bounds(exlo,10**15)[0],integer_bounds(exhi,10**15)[1])
    printed_low=F(re.search(r'r_lower\(beta\) = ([0-9.]+)',text).group(1))
    assert printed_low<=lo or printed_low>hi
    print('  printed r_lower <= true r',printed_low<=lo,'true r floor at 1e22',
          integer_bounds(lo,10**22)[0])


def optimum(data,beta,extra):
    # The flat vector dominates over the whole admissible domain; see the report.
    # Monotonic E(P + extra*x^14) isolates the unique maximum of x exp(-kappa cost).
    rho = rho_at(beta)
    k = kappa(rho)
    grid = 10**16
    left, right = 198*(grid//1000), 199*(grid//1000)
    def slope(i):
        x = F(i,grid)
        return k*(prices(data,11,x,rho)['EP']+14*extra*x**14)-1
    assert slope(left)<0<slope(right)
    while right-left>1:
        mid = (left+right)//2
        if slope(mid)>0:
            right=mid
        else:
            left=mid
    x,y = F(left,grid), F(right,grid)
    cost = prices(data,11,x,rho)['P']+extra*x**14
    # Lower witness is at x itself. The upper bound covers the WHOLE interval.
    low, high = minus_exp(k*cost)
    rlo, rhi = bessel(beta)
    return left, right, x*low-rhi, y*high-rlo


def bracket(data,extra):
    unit = 10**10
    low,high = 8036100000,8036300000
    def bounds(i):
        return optimum(data,F(i,unit),extra)
    assert bounds(low)[2]>0 and bounds(high)[3]<0
    while high-low>1:
        mid = (low+high)//2
        _,_,lower,upper = bounds(mid)
        if lower>0:
            low=mid
        else:
            assert upper<0
            high=mid
    print('optimum, reserve copies',extra,'beta bracket numerators / 1e10',low,high)
    for i in (low,high):
        left,right,a,b = bounds(i)
        print('  beta numerator',i,'x bracket / 1e16',left,right,'margin bounds / 1e18',
              integer_bounds(a,10**18)[0],integer_bounds(b,10**18)[1])


def main(scratch):
    both = json.loads((scratch/'prices.json').read_text())
    for d in both.values():
        for name in ('S','Z','HC'):
            d[name] = {int(n):c for n,c in d[name].items()}
    beta, endpoint = F(4,5),F(80361,100000)
    x10,x11 = F(3971,20000),F(1987,10000)
    for file,r,z,x,c,rho in [
        ('cert_45_r10.out',10,beta,x10,F(493,100000),rho_at(beta)),
        ('cert_45_r10_row2165const.out',10,beta,x10,F(494,100000),F(25,36)),
        ('cert_45_r11.out',11,beta,x11,F(4773,10**6),rho_at(beta)),
        ('cert_endpoint.out',11,endpoint,x11,F(4773,10**6),rho_at(endpoint))]:
        check_record(both[str(r)],file,r,z,x,c,rho)
    next_beta=F(80362,100000)
    assert x11*minus_exp(kappa(rho_at(next_beta))*F(4773,10**6))[1]<bessel(next_beta)[0]
    for extra in (0,1):
        bracket(both['11'],extra)
    x=F(1,5)
    cube_ceiling_lb=x*minus_exp(48*kappa(rho_at(beta))*x**6)[0]
    assert cube_ceiling_lb>F('0.19805')>F('0.194872')>bessel(beta)[1]
    print('cube-only ceiling exceeds 0.19805; fixed parameters fail at 0.80362')
    for x in (F('.1985'),x10):
        pr=prices(both['10'],10,x,rho_at(beta))
        d_old=6585990
        r6=4+F(25**6+1,1296)+2*5**6+F(2,125)*(19**6+5**6)
        old_z=(48*x**6+8*x**8+720*x**10+10228*x**12+220000*x**14
               +2*d_old*x**16*pr['T'])
        old_h=(4*x**4+712*x**8+F(2*51971,5)*x**10+r6/3*x**12
               +3219896*x**14+4*d_old*x**16*pr['T'])
        print('x',x,'old Z,H and new Z,H floors',*(display(v,12) for v in (old_z,old_h,pr['Z'],pr['H'])))
    pr=prices(both['11'],11,x11,rho_at(endpoint))
    ordinary_tail=both['11']['DS']*x11**24*pr['T']
    print('endpoint finite S, finite U, ordinary tail floors',
          *(display(v,12) for v in (pr['S']-ordinary_tail,pr['U']-ordinary_tail,ordinary_tail)))


if __name__=='__main__':
    main(Path(sys.argv[1]))
