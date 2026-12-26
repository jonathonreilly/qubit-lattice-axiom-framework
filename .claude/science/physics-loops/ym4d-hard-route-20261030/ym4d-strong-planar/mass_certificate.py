"""Produce or replay the finite profile certificate for the infinite planar interior.

Run with nice -n 10 under the repository numeric lock. The witness search
uses floats. The replay uses fractions for every operation.
"""

import argparse
from fractions import Fraction as F
import json
from math import ceil, floor
from pathlib import Path

from local_certificate import leaf_defect, finite_loss, guard, susceptibility, through_cap


SCALE = 10**10
PRICE_SCALE = 10**9


def rounded_up(value, scale=PRICE_SCALE):
    return F(ceil(value * scale), scale)


def coefficients(b):
    # Fractions enclose analytic series at every physical 0 <= s <= b.
    defect = leaf_defect(b)
    small = b*b*(b + F(3, 4))**2 / 96
    assert 4 * defect <= F(1, 16)
    x = b/4
    prices = {}
    for m in (2, 3, 4):
        n = m - 1
        error = b*b*n*defect / (4*(1 - n*defect))
        assert defect + error <= F(1, 16)
        assert susceptibility(1, defect, error) <= F(100, 99)
        direct = rounded_up(x * susceptibility(m, defect))
        factor = susceptibility(n, defect)*susceptibility(1, small, error)
        cross = rounded_up(x*x * through_cap(b,m,factor))
        # This comparison is used only to bound the long walks at the endpoint.
        assert direct <= x/(1-m*x*x) and cross <= x*x/(1-m*x*x)
        prices[m] = direct, cross
    return x, prices


def neighbours(site):
    t, i = site
    return ((t-1, i), (t+1, i), (t, (i-1) % 4), (t, (i+1) % 4))


def parity(site):
    return (site[0] + site[1]) % 2


def reduced(radius):
    return [(t, i) for t in range(radius + 1) for i in range(3)]


def all_sites(radius):
    return [(t, i) for t in range(-radius, radius+1) for i in range(4)]


def expand(rows, convert):
    return {(t, i): convert(rows[abs(t)][min(i, 4-i)])
            for t, i in all_sites(len(rows)-1)}


def shrink(table, radius, convert):
    return [[convert(table[t, i]) for i in range(3)] for t in range(radius+1)]


def child_map(h, rung, radius, x, price, kept=0):
    d4, c4 = price[4]
    d2, c2 = price[2]
    sites = all_sites(radius)
    fringe = all_sites(radius + 1)
    mass = {k: h[k] + rung.get(k[0], 0) for k in sites}
    w = {k: int(k == (0, 0)) + sum(
        value * mass.get((k[0]-t, (k[1]-i) % 4), 0)
        for (t, i), value in h.items()) for k in fringe}
    retained_at = lambda e: sum(h.get(k, 0) for k in neighbours(e))
    indirect = {e: w[e] + retained_at(e) + rung.get(e[0], 0)
                for e in fringe if parity(e) != kept}
    next_h = {}
    for j in sites:
        if parity(j) != kept:
            next_h[j] = x * indirect[j]
        else:
            next_h[j] = (d4*(w[j] + rung.get(j[0], 0))
                         + c4*sum(indirect[e] - h[j] for e in neighbours(j)))
    next_rung = {}
    pin_loss = 0
    for t in range(-radius, radius + 1):
        direct = sum(h[t,i] for i in range(4) if parity((t,i)) == kept)
        direct += rung.get(t-1, 0) + rung.get(t+1, 0)
        via = sum(indirect[t,i] - rung.get(t, 0) for i in range(4) if parity((t,i)) != kept)
        value = d2*direct + c2*via
        if t == 0:
            pin_loss = value
            value = 0
        next_rung[t] = value
    return next_h, next_rung, pin_loss


def mass_map(caps, loss, x, price, kept=0):
    r, e, b = caps
    mr, me = r + 2*b, e + 2*b
    wr, we = 1+r*mr+e*me, r*me+e*mr
    if kept:
        wr, we = we, wr
    d4, c4 = price[4]
    d2, c2 = price[2]
    return (d4*(wr+2*b) + c4*(4*we+12*r+8*b),
            x*(we+4*r+2*b),
            d2*(r+2*b) + c2*(we+4*r) - loss)


def far_map(values, caps, x, price, child_kept=0):
    v, zr, ze = values
    r, e, b = caps
    mr, me = r+2*b, e+2*b
    if child_kept:
        mr, me = me, mr
    gr, ge = 1+2*(mr*zr+me*ze), 1+2*(mr*ze+me*zr)
    d4, c4 = price[4]
    return gr+4*x*ge+12*c4*v, d4*v, x*ge+4*c4*v


def root_map(v, z, far, caps, low, low_rung, radius, x, price, child_kept=0, kept=1):
    vf, zr, ze = far
    r, e, b = caps
    mr, me = r+2*b, e+2*b
    if child_kept:
        mr, me = me, mr
    def cap(k):
        return zr if parity(k) == kept else ze
    def msg(k):
        return low[k] + low_rung[k[0]]
    def g(k):
        if k == (0,0):
            return 0
        baseline = (mr*zr+me*ze) if parity(k) == kept else (mr*ze+me*zr)
        saved = 0
        for (t,i) in low:
            a = (k[0]-t, (k[1]-i) % 4)
            saved += msg((t,i)) * (cap(a) - z.get(a, cap(a)))
        return 1 + 2*(baseline-saved)
    pin = (0,0)
    def degree(k):
        return 3 if pin in neighbours(k) else 4
    sites = all_sites(radius)
    gv = {k:g(k) for k in all_sites(radius+1)}
    nv, nz = {}, {}
    for j in sites:
        if j == pin:
            nv[j], nz[j] = 0, 0
        elif parity(j) == kept:
            near = [q for q in neighbours(j) if q != pin]
            nv[j] = gv[j] + x*sum(gv[q] for q in near) + sum(
                price[degree(k)][1] * v.get(k, vf)
                for q in near for k in neighbours(q) if k != j and k != pin)
            nz[j] = price[degree(j)][0] * v[j]
        else:
            nv[j] = 0
            nz[j] = x*gv[j] + sum(price[degree(k)][1]*v.get(k, vf)
                                 for k in neighbours(j) if k != pin)
    return nv, nz


def inflate(fn, initial):
    values = initial
    for _ in range(200):
        values = tuple(v + 1e-8 for v in fn(values))
        if max(values) > 20:
            raise ArithmeticError("no bounded comparison at this point")
    return tuple(ceil(v*SCALE) for v in values)


def generate(b, child_radius, root_radius, child_kept=0, root_kept=1):
    xq, pq = coefficients(b)
    x = float(xq)
    price = {m:tuple(map(float, pair)) for m,pair in pq.items()}
    sites = all_sites(child_radius)
    h = dict.fromkeys(sites, 0.)
    rung = dict.fromkeys(range(-child_radius, child_radius+1), 0.)
    for _ in range(65):
        hn, bn, _ = child_map(h, rung, child_radius, x, price, child_kept)
        # Downward integer rounding, and a small slack on positive entries.
        h = {k:max(0, floor(val*SCALE-0.01)) / SCALE for k,val in hn.items()}
        rung = {t:max(0, floor(val*SCALE-0.01)) / SCALE for t,val in bn.items()}
    _, _, loss = child_map(h, rung, child_radius, x, price, child_kept)
    initial = (sum(val for k,val in h.items() if parity(k)==child_kept),
               sum(val for k,val in h.items() if parity(k)!=child_kept), sum(rung.values()))
    caps = inflate(lambda vals: mass_map(vals, loss, x, price, child_kept), initial)
    capf = tuple(val/SCALE for val in caps)
    far = inflate(lambda vals: far_map(vals, capf, x, price, child_kept), (0.,0.,0.))
    farf = tuple(val/SCALE for val in far)
    sites = all_sites(root_radius)
    v = {k:farf[0] if parity(k)==root_kept else 0. for k in sites}
    z = {k:farf[1] if parity(k)==root_kept else farf[2] for k in sites}
    v[0,0] = z[0,0] = 0.
    for _ in range(70):
        vn, zn = root_map(v,z,farf,capf,h,rung,root_radius,x,price,child_kept,root_kept)
        v = {k:min(farf[0], val+1e-8) if parity(k)==root_kept and k!=(0,0) else 0.
             for k,val in vn.items()}
        z = {k:min(farf[1] if parity(k)==root_kept else farf[2], val+1e-8)
             if k != (0,0) else 0. for k,val in zn.items()}
    def cap_up(table, radius, bound):
        return [[min(bound((t,i)), ceil(table[t,i]*SCALE)) for i in range(3)]
                for t in range(radius+1)]
    return dict(beta=[b.numerator,b.denominator], parity=[child_kept,root_kept],
                child=shrink(h,child_radius,lambda a:round(a*SCALE)),
                rung=[round(rung[t]*SCALE) for t in range(child_radius+1)],
                caps=list(caps), far=list(far), front=cap_up(v,root_radius,lambda k:far[0]),
                root=cap_up(z,root_radius,lambda k:far[1 if parity(k)==root_kept else 2]))


def verify(data):
    b = F(*data["beta"])
    assert 0 < b <= F(53,100) and b < F(8,15)
    assert len(data["caps"]) == len(data["far"]) == 3
    assert len(data["child"]) == len(data["rung"]) >= 1
    assert len(data["front"]) == len(data["root"]) >= 2
    for key in ("child","front","root"):
        assert all(len(row)==3 and all(isinstance(n,int) and n>=0 for n in row)
                   for row in data[key])
    x, price = coefficients(b)
    child_kept, root_kept = data["parity"]
    assert child_kept in (0,1) and root_kept in (0,1)
    number = lambda n: F(n,SCALE)
    h = expand(data["child"],number)
    n = len(data["child"])-1
    rung = {t:number(data["rung"][abs(t)]) for t in range(-n,n+1)}
    assert rung[0] == 0
    caps = list(map(number,data["caps"]))
    hn, bn, loss = child_map(h,rung,n,x,price,child_kept)
    assert all(0 <= h[k] <= hn[k] for k in h)
    assert all(0 <= rung[t] <= bn[t] for t in rung)
    for i,p in enumerate((child_kept,1-child_kept)):
        assert sum(val for k,val in h.items() if parity(k)==p) <= caps[i]
    assert sum(rung.values()) <= caps[2]
    assert all(0 <= new <= old for new,old in zip(mass_map(caps,loss,x,price,child_kept),caps))
    far = list(map(number,data["far"]))
    assert all(0 <= new <= old for new,old in zip(far_map(far,caps,x,price,child_kept),far))
    v, z = expand(data["front"],number), expand(data["root"],number)
    assert v[0,0] == z[0,0] == 0
    assert all(0 <= v[k] <= far[0] and 0 <= z[k] <= far[1 if parity(k)==root_kept else 2]
               for k in z)
    vn, zn = root_map(v,z,far,caps,h,rung,len(data["root"])-1,x,price,child_kept,root_kept)
    assert all(0 <= vn[k] <= v[k] and 0 <= zn[k] <= z[k] for k in z)
    hn, he, br = caps
    H = hn+he
    corner, bridge = z[0,1], z[1,0]
    weight = 2*bridge/corner
    assert H < 1 and 1 <= weight <= 3
    q = (2*corner*(1+H)+8*bridge*br)/(1-H)
    guard()
    return q


def array_literal(values):
    if isinstance(values,list):
        return "#[" + ",".join(map(array_literal,values)) + "]"
    return str(values)


def write_lean_witness(file, data, power):
    nums = [*data["beta"], *data["parity"], data["child"], data["rung"], data["caps"],
            data["far"], data["front"], data["root"]]
    lines = ["import PlanarProfile", "namespace PlanarWitness", "open PlanarProfile",
             "set_option Elab.async false", "set_option maxHeartbeats 0",
             "set_option maxRecDepth 32768", "def a : Data := ⟨" +
             ",\n  ".join(map(array_literal,nums)) + "⟩",
             "def b := PlanarEdge.q a.betaN a.betaD", "def p := prices b"]
    tests = [("shape","validShape a"), ("scalar","checkPrice b"),
             ("mass","massCheck a p"), ("tails","farCheck a p")]
    for label,check,key in (("child","childRow","child"),("root","rootRow","root")):
        tests += [(label+str(t),f"{check} a p {t}") for t in range(len(data[key]))]
    tests.append(("edge",f"edgeCheck a {power}"))
    for name,condition in tests:
        lines += [f"theorem {name} : {condition} = true := by decide +kernel",
                  f"#print axioms {name}"]
    file.write_text("\n".join(lines+["end PlanarWitness",""]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file",type=Path)
    parser.add_argument("--generate",type=F,metavar="BETA")
    parser.add_argument("--radii",type=int,nargs=2,default=(3,4))
    parser.add_argument("--parity",type=int,nargs=2,choices=(0,1),default=(0,1),
                        help="retained parities in child and root")
    parser.add_argument("--lean",type=Path,help="write closed Lean checks for the verified input")
    parser.add_argument("--power",type=int,default=48,help="physical square side is two to this power")
    args = parser.parse_args()
    guard()
    if args.generate is not None:
        assert all(1 <= radius <= 32 for radius in args.radii)
        data = generate(args.generate,*args.radii,*args.parity)
        q = verify(data)
        args.file.write_text(json.dumps(data,indent=2)+"\n")
    else:
        data = json.loads(args.file.read_text())
        q = verify(data)
    assert 1 <= args.power <= 128
    b = F(*data["beta"])
    error = finite_loss(b,args.power)
    print("bulk q",q,"guide",float(q),"strict",q < 1,flush=True)
    print("finite-square loss cap",error,"margin",1-q-error,"strict",q+error < 1,flush=True)
    if args.generate is None and q+error >= 1:
        raise ArithmeticError("finite-square criterion failed")
    if args.lean is not None:
        assert q + error < 1
        write_lean_witness(args.lean,data,args.power)
    guard()


if __name__ == "__main__":
    main()
