"""Exact arithmetic for the short written witness in section 7.4."""
from fractions import Fraction as F
from math import floor

from local_certificate import finite_loss, guard, susceptibility
from source_first import cavity_prices, green_caps
from mass_certificate import PRICE_SCALE, SCALE, neighbours


def main():
    guard()
    beta = F(25859, 50000)
    x, d2, c2, d4, c4 = (F(n, 100000) for n in (12930, 13034, 1677, 13138, 1692))
    defect = 25*beta**4 / (96+192*beta**2)
    assert defect < F("0.01214")
    assert beta/4 <= x
    assert beta/4*susceptibility(2,F("0.01214")) <= d2
    assert beta/4*susceptibility(4,F("0.01214")) <= d4
    assert (beta/4)**2*F("1.003") <= c2 and (beta/4)**2*F("1.012") <= c4

    a,b,c = 1324,192,53
    d,e,f,j = 190,56,26,41
    ub,ud,uf = a+c+2*e, a+2*e+j, c+2*e+j
    child = [
        10000*d4 + 2*c4*(ub+ud-2*a)-a, x*ub-b, 2*c4*(ub+uf-2*c)-c,
        x*ud-d, d4*j+c4*(ub+ud+uf-3*e)-e, x*uf-f,
        2*d2*e+c2*(ud+uf-2*j)-j,
    ]
    assert min(child) >= 0

    n = [1841,600,149]
    p = [10000,1605,278]
    at = lambda row, t: row[abs(t)] if abs(t)<len(row) else 0
    hit = []
    for t in range(3):
        n1 = at(n,t-1)+at(n,t+1)
        n2 = at(n,t-2)+at(n,t+2)
        p1 = at(p,t-1)+at(p,t+1)
        hit.append(c4*(2*n[t]+4*n1+n2)+(d2+2*c2)*p[t]+c2*p1-n[t])
        if t:
            hit.append((2*d4+4*c4)*n[t]+2*c4*n1+d2*p1-p[t])
    assert min(hit) >= 0

    nn,nh,hn,hh = 12*c4,2*d4+8*c4,d2+4*c2,2*d2
    det = (1-nn)*(1-hh)-nh*hn
    assert nn<1 and hh<1 and det>0
    m0, ma, mu = F("0.1761"), F("0.0328"), F("0.0492")
    assert (a+2*b+c, d+2*e+f, d+2*e+f+4*j) == (10000*m0,10000*ma,10000*mu)
    saved = d4*((1+m0*m0+2*ma*mu)*n[0]+2*m0*(ma+mu)*n[1]+2*ma*mu*n[2])/10000
    assert saved > F("0.025249")
    H,B = F("0.2939"),F("0.0168")
    assert m0+2*ma <= H and F(82,10000) <= B
    for vn,vp,upper,lower_phi,lower_gain,cap in [
        (1+4*x, 2*x, F("0.3018"), F("1.5865"), F("0.0400"), H),
        (F(0), F(1), F("0.0508"), F("1.5607"), F("0.0394"), B),
    ]:
        assert d4*(vn*(1-hh)+vp*hn) < upper*det
        assert lower_phi*det < vn*nh+vp*(1-nn)
        assert lower_phi*F("0.025249") > lower_gain
        assert upper*(1+H*(H+4*B))-lower_gain < cap

    roots = [v*(SCALE//100000) for v in (143916,103522,81187)]
    assert all(v>=w for v,w in zip(roots,green_caps(beta)))
    actual = cavity_prices(beta,roots)
    pv = {i:F(v,100000) for i,v in zip((2,3,4),(13081,13160,13239))}
    assert all(F(actual[i],PRICE_SCALE)<=v for i,v in pv.items())
    source = {(3,0):F("0.12503"),(4,0):F("0.12368"),(4,1):F("0.12369"),(4,2):F("0.12370")}
    step = {(3,4):F("1.01145"),(4,3):F("1.01141"),(4,4):F("1.01156")}
    for (k,r),v in source.items():
        alpha = pv[k-1]
        t3,t4 = alpha*pv[2],alpha*pv[3]
        assert pv[k] <= v*(1+r*t3/(1-t3)+(k-r)*t4/(1-t4))
    for (k,i),v in step.items():
        assert pv[i-1] <= v*pv[i]*(1-pv[k-1]*pv[i-1])

    Z = F("0.3015")
    z = {k:F(val,10000) for k,val in [
        ((0,0),0),((0,1),2591),((0,2),2898),((1,0),2597),((1,1),2895),((2,0),2959)]}
    key = lambda k:(abs(k[0]),min(k[1],4-k[1]))
    value = lambda k:z.get(key(k),Z)
    degree = lambda k:3 if sum(key(k))==1 else 4
    G = 1+2*(H+4*B)*Z
    far_slack = Z-source[4,0]*(G+4*step[4,4]*Z)
    root = []
    for k in list(z)[1:]:
        adjacent = neighbours(k)
        free = [v for v in adjacent if v!=(0,0)]
        dep = degree(k)
        r = sum(degree(v)==3 for v in free)
        savings = F(a,10000)*(Z-z[k])
        for v in adjacent:
            m = F(d+j,10000) if v[0]!=k[0] else F(b,10000)
            savings += m*(Z-value(v))
        if sum(k)>=2:
            savings += {(0,2):F(c,10000),(1,1):F(e+j,10000),(2,0):0}[k]*Z
        rhs = G-2*savings+sum(step[dep,degree(v)]*value(v) for v in free)
        root.append(z[k]-source[dep,r]*rhs)
    assert min([far_slack,*root])>=0

    u,v = z[0,1],z[1,0]
    assert 1<=2*v/u<=3
    q = (2*u*(1+H)+8*v*B)/(1-H)
    error = finite_loss(beta,24)
    assert q == F(35270133,35305000) and error < F("0.00089") and q+error<1
    print("child row slack, floor in 1e-6 of displayed integer units:", [floor(w*10**6) for w in child])
    print("first-visit slack, same units:", [floor(w*10**6) for w in hit])
    print("root and far slack, floor at 1e-8:", [floor(w*10**8) for w in [*root,far_slack]])
    print("short edge",beta,"bulk",q,"physical allowance",error,"positive margin",1-q-error)
    guard()


if __name__ == "__main__":
    main()
