"""Root coupling by source deletion. Run one nice process under the numeric lock."""

import argparse
from fractions import Fraction as F
from functools import lru_cache
import json
from math import ceil, isqrt
from pathlib import Path

from local_certificate import leaf_defect, finite_loss, guard, susceptibility, through_cap
from mass_certificate import (
    PRICE_SCALE, SCALE, array_literal, child_map, coefficients, expand, generate,
    mass_map, neighbours, parity, reduced, rounded_up,
)


K_SCALE = 10**22
PIN = (0, 0)


def green_caps(b):
    x = b/4
    roots = [1-4*x, 1-4*x*x, 1+4*x]
    return [isqrt(SCALE*SCALE*v.denominator//v.numerator)+1 for v in roots]


def cavity_prices(b, caps):
    x = b/4
    defect = leaf_defect(b)
    small = b*b*(b+F(3,4))**2/96
    # Fourier on the four-cycle leaves three inverse square roots.
    invs = [F(v,SCALE) for v in caps]
    roots = [1-4*x, 1-4*x*x, 1+4*x]
    assert len(invs)==3 and all(v>0 and v*v*r>=1 for v,r in zip(invs,roots))
    green = (invs[0]+2*invs[1]+invs[2])/4
    beyond_four = 1-4*x*x-1/green-22*x**4
    assert beyond_four >= 0
    result = [rounded_up(x)]
    for d in range(1,5):
        n = d-1
        error = b*b*n*defect/(4*(1-n*defect))
        assert defect+error <= F(1,16) and susceptibility(1,defect,error) <= F(100,99)
        cross = through_cap(b,d,susceptibility(n,defect)*susceptibility(1,small,error))
        four = 3*d+d*(d-1)-2*(d==4)
        first_return = four*x**4+beyond_four
        assert cross*first_return < 1
        result.append(rounded_up(x*susceptibility(d,defect)/(1-cross*first_return)))
    assert result == sorted(result) and 3*result[3]<1
    return [int(val*PRICE_SCALE) for val in result]


def key(site):
    return abs(site[0]), min(site[1],4-site[1])


@lru_cache(maxsize=8192)
def nb(site):
    return neighbours(site)


def path_kernel(start, pin, prices, depth, local_price=None, memory=0):
    """Outward integer weights to each terminal, then a geometric tail.

    The prefix is simple. At the next vertex its missing neighbours include
    the entire prefix and the real pin. No cycle identification is used.
    """
    by_target = {}
    tail_steps = 0
    visited = set()
    path = []
    if pin is not None:
        visited.add(pin)
    if start in visited:
        return {}, F(0)

    def visit(site, parent_weight, left):
        nonlocal tail_steps
        free = [v for v in nb(site) if v not in visited]
        charge = prices[len(free)]
        if local_price is not None:
            charge = min(charge, local_price.quote(site,tuple(path[-memory:]),pin))
        weight = (parent_weight*charge + PRICE_SCALE-1)//PRICE_SCALE
        terminal = key(site) if pin is not None else site
        by_target[terminal] = by_target.get(terminal,0)+weight
        if left == 1:
            tail_steps += weight*len(free)
            return
        visited.add(site)
        path.append(site)
        for v in free:
            visit(v,weight,left-1)
        path.pop()
        visited.remove(site)
    visit(start,K_SCALE,depth)
    # After a nonempty prefix at most three forward neighbours survive.
    tail = F(tail_steps*prices[3], K_SCALE*(PRICE_SCALE-3*prices[3]))
    return {j:F(weight,K_SCALE) for j,weight in by_target.items()}, tail


def verify_child(data):
    b = F(*data["beta"])
    x, price = coefficients(b)
    kept = data["parity"][0]
    assert kept in (0,1) and len(data["rung"])==len(data["child"])
    assert len(data["caps"])==3
    number = lambda n:F(n,SCALE)
    h = expand(data["child"],number)
    n = len(data["child"])-1
    rung = {t:number(data["rung"][abs(t)]) for t in range(-n,n+1)}
    caps = list(map(number,data["caps"]))
    hn, bn, loss = child_map(h,rung,n,x,price,kept)
    assert rung[0]==0 and all(0<=h[k]<=hn[k] for k in h)
    assert all(0<=rung[t]<=bn[t] for t in rung)
    assert all(sum(val for k,val in h.items() if parity(k)==p)<=caps[i]
               for i,p in enumerate((kept,1-kept)))
    assert sum(rung.values())<=caps[2]
    assert all(0<=new<=old for new,old in zip(mass_map(caps,loss,x,price,kept),caps))
    return caps, {k:h[k]+rung[k[0]] for k in h}


def root_weights(data):
    b = F(*data["beta"])
    depth, window = data["depth"], len(data["z"])-1
    assert 1<=depth<=14 and 1<=window<=32
    prices = cavity_prices(b,data["inverseRoots"])
    local_price = None
    memory = 0
    if "rootGreens" in data:
        from gram import cached_pricing
        local_price = cached_pricing(b,False,data["rootGreens"],data["gramRounds"],data["gramCut"])
        memory = data["rootGramMemory"]
        assert 1 <= memory <= 12
    full, tail = path_kernel(PIN,None,prices,depth,local_price,memory)
    far_mass = sum(full.values())+tail
    near = {k:path_kernel(k,PIN,prices,depth,local_price,memory) for k in reduced(window)}
    return far_mass, near


def root_step(z, far, caps, low, near):
    mr = caps[0]+caps[1]+4*caps[2]
    max_g = 1+2*mr*far
    @lru_cache(maxsize=None)
    def g(k):
        if k==PIN:
            return 0
        saved = sum(val*(far-z.get(key((k[0]-t,(k[1]-i)%4)),far))
                    for (t,i),val in low.items())
        return max_g-2*saved
    return {k:sum(weight*g(j) for j,weight in kernel.items())+tail*max_g
            for k,(kernel,tail) in near.items()}


def message_table(data,caps,low):
    far = F(data["zFar"],SCALE)
    z = {(t,i):F(row[i],SCALE) for t,row in enumerate(data["z"]) for i in range(3)}
    max_g = 1+2*(caps[0]+caps[1]+4*caps[2])*far
    def scaled(k):
        if k==PIN:
            return 0
        saved = sum(val*(far-z.get(key((k[0]-t,(k[1]-i)%4)),far))
                    for (t,i),val in low.items())
        return ceil(SCALE*(max_g-2*saved))
    size = len(data["z"])+data["depth"]
    return [[scaled((t,i)) for i in range(3)] for t in range(size)], ceil(SCALE*max_g)


def build(b, child_radius, root_radius, depth, kept):
    # Use the existing child generator. The root below uses only its child data.
    old = generate(b,child_radius,2,kept,1)
    data = {k:old[k] for k in ("beta","parity","child","rung","caps")}
    data["depth"] = depth
    data["inverseRoots"] = green_caps(b)
    data["z"] = [[0,0,0] for _ in range(root_radius+1)]
    caps, low = verify_child(data)
    far_mass, near = root_weights(data)
    mass = caps[0]+caps[1]+4*caps[2]
    assert 2*mass*far_mass < 1
    far = F(ceil(SCALE*far_mass/(1-2*mass*far_mass))+5,SCALE)
    data["zFar"] = int(far*SCALE)
    near_f = {k:({j:float(v) for j,v in row.items()},float(tail))
              for k,(row,tail) in near.items()}
    c = list(map(float,caps))
    l = {k:float(v) for k,v in low.items()}
    vf = float(far)
    z = {k:vf for k in near}
    z[PIN] = 0.
    for _ in range(50):
        new = root_step(z,vf,c,l,near_f)
        z = {k:min(vf,v+1e-9) if k!=PIN else 0. for k,v in new.items()}
    data["z"] = [[min(int(far*SCALE),ceil(SCALE*z[t,i])) for i in range(3)]
                 for t in range(root_radius+1)]
    data["messages"],data["messageFar"]=message_table(data,caps,low)
    return data


def verify(data,power):
    assert 1<=power<=128
    caps,low = verify_child(data)
    far_mass,near = root_weights(data)
    far = F(data["zFar"],SCALE)
    assert far_mass*(1+2*(caps[0]+caps[1]+4*caps[2])*far) <= far
    z = {(t,i):F(row[i],SCALE) for t,row in enumerate(data["z"]) for i in range(3)}
    assert z[PIN] == 0 and all(0<=v<=far for v in z.values())
    given = root_step(z,far,caps,low,near)
    assert all(0<=given[k]<=z[k] for k in z)
    messages,message_far=message_table(data,caps,low)
    assert (messages,message_far)==(data["messages"],data["messageFar"])
    assert far_mass*message_far<=data["zFar"]
    for k,(row,tail) in near.items():
        assert sum(w*messages[j[0]][j[1]] for j,w in row.items())+tail*message_far<=z[k]*SCALE
    u,a = z[0,1],z[1,0]
    H,B = caps[0]+caps[1],caps[2]
    assert H<1 and 0<u<=2*a<=3*u
    q = (2*u*(1+H)+8*a*B)/(1-H)
    b = F(*data["beta"])
    eps = finite_loss(b,power)
    guard()
    return q,eps


def write_lean(file,data,power):
    z=data["z"]
    far=data["zFar"]
    b=F(*data["beta"])
    prices=cavity_prices(b,data["inverseRoots"])
    core=[*data["beta"],*data["parity"],data["child"],data["rung"],data["caps"],
          [0,far,far],[[0,0,0] for _ in z],z]
    extra=[data["depth"],data["inverseRoots"],prices,data["messages"],data["messageFar"]]
    lines=["import SourceFirst","namespace SourceWitness","open PlanarProfile SourceFirst",
           "set_option Elab.async false","set_option maxHeartbeats 0","set_option maxRecDepth 32768",
           "def a : Data := ⟨"+",\n  ".join(map(array_literal,core))+"⟩",
           "def w : Witness := ⟨a,"+",\n  ".join(map(array_literal,extra))+"⟩",
           "def p := prices (PlanarEdge.q a.betaN a.betaD)"]
    tests=[("shapeCheck","shape w"),("pricesChecked","priceCheck w"),("mass","massCheck a p")]
    tests += [(f"child{t}",f"childRow a p {t}") for t in range(len(data["child"]))]
    tests += [(f"message{t}",f"messageRow w {t}") for t in range(len(data["messages"]))]
    tests.append(("farResponse","fullRow w"))
    tests += [(f"site{t}_{i}",f"nearSite w {t} {i}") for t in range(len(z)) for i in range(3)]
    tests.append(("edge",f"edgeCheck a {power}"))
    for name,cond in tests:
        lines += [f"theorem {name} : {cond} = true := by decide +kernel",f"#print axioms {name}"]
    file.write_text("\n".join(lines+["end SourceWitness",""]))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file",type=Path)
    parser.add_argument("--generate",type=F,metavar="BETA")
    parser.add_argument("--radii",type=int,nargs=2,default=(4,4))
    parser.add_argument("--depth",type=int,default=7)
    parser.add_argument("--child-kept",type=int,choices=(0,1),default=0)
    parser.add_argument("--power",type=int,default=48)
    parser.add_argument("--lean",type=Path,help="emit the closed kernel checks")
    args=parser.parse_args()
    guard()
    if args.generate is not None:
        assert 1<=args.depth<=14 and all(1<=r<=32 for r in args.radii)
        data=build(args.generate,*args.radii,args.depth,args.child_kept)
    else:
        data=json.loads(args.file.read_text())
    q,eps=verify(data,args.power)
    if args.generate is not None:
        args.file.write_text(json.dumps(data,indent=2)+"\n")
    if args.generate is None and q+eps >= 1:
        raise ArithmeticError("finite-square criterion failed")
    if args.lean is not None:
        assert q+eps<1
        write_lean(args.lean,data,args.power)
    print("bulk q",q,"guide",float(q),"margin",1-q-eps,"strict",q+eps<1)
    guard()


if __name__=="__main__":
    main()

