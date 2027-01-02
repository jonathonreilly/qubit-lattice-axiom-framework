"""Rational replay of the short two-parity certificate. All data are printed in the note."""
from fractions import Fraction as F
from math import comb, floor
from pathlib import Path
import argparse
import json

from local_certificate import leaf_defect, finite_loss, guard, susceptibility
from mass_certificate import neighbours


def angle(site):
    t, i = site
    return abs(t), min(i % 4, (-i) % 4)


def lookup(table, site):
    t, i = angle(site)
    return table[t][i] if t < len(table) else F(0)


def shift(site, offset):
    return site[0]-offset[0], (site[1]-offset[1]) % 4


def write_lean(path, data):
    """Emit small constants. The Lean file reconstructs each row from its neighbours."""
    beta = F(data["beta"])
    dist = max(t+i for t,i in data["rootSites"])
    def rectangle(near,far,centre):
        values = dict(zip(map(tuple,data["rootSites"]),data[near]))
        values[0,0] = centre
        return [[values.get((t,i),data[far]) for i in range(3)] for t in range(dist+1)]
    def literal(x):
        if isinstance(x,list):
            return "#["+ ",".join(map(literal,x)) +"]"
        return str(x)
    params = [beta.numerator,beta.denominator,data["grid"],data["priceGrid"],data["power"],
              data["normalParts"],data["rungParts"],data["hits"],data["childPrices"],data["caps"],
              data["unpinned"],data["gains"],data["inverseRoots"],data["rootPrices"],
              data["sourcePrices"],data["stepPrices"],rectangle("near","far",0),
              rectangle("credits","farCredit",0),data["far"],data["farCredit"]]
    lines = ["import SplitTests","namespace SplitWitness","open SplitTests",
             "set_option Elab.async false","set_option maxHeartbeats 0","set_option maxRecDepth 32768",
             "def w : Witness := ⟨"+",\n".join(map(literal,params))+"⟩"]
    checks = [("prices","rootPrices w && pricesST w"),("totals","massRows w"),
              ("square","outer w"),("smaller","smallerSquare w")]
    for mode,table0 in enumerate(data["normalParts"]):
        for t in range(len(table0)):
            checks.append((f"child{mode}_{t}",f"childLine w {mode} {t}"))
    for t in range(len(data["hits"][0])):
        checks.append((f"visit{t}",f"visitLine w {t}"))
    for t in range(dist+1):
        for i in range(3):
            checks.append((f"root{t}_{i}",f"rootLine w ({t},{i}) false"))
    checks.append(("farRow",f"rootLine w ({2*dist+8},0) true"))
    for name,term in checks:
        lines.extend([f"theorem {name} : ({term}) = true := by decide +kernel",f"#print axioms {name}"])
    path.write_text("\n".join(lines+["end SplitWitness",""]))


def main():
    guard()
    parser = argparse.ArgumentParser()
    parser.add_argument("--lean",type=Path)
    args = parser.parse_args()
    data = json.loads(Path(__file__).with_name("split_witness.json").read_text())
    beta = F(data["beta"])
    grid, price_grid = data["grid"], data["priceGrid"]
    from_grid = lambda row: [F(v, grid) for v in row]
    quote = lambda row: [F(v, price_grid) for v in row]
    x, direct2, through2, direct4, through4 = quote(data["childPrices"])
    physical = beta/4
    defect = leaf_defect(beta)
    assert F("0.519") <= beta <= F("0.525") and physical <= x
    assert physical*susceptibility(2,defect) <= direct2
    assert physical*susceptibility(4,defect) <= direct4
    crossing = {2:F("0.9975"),3:F("1.0011"),4:F("1.0047")}
    assert physical**2*crossing[2] <= through2 and physical**2*crossing[4] <= through4
    parts = [[from_grid(row) for row in part] for part in data["normalParts"]]
    rungs = [from_grid(row) for row in data["rungParts"]]
    radius = len(parts[0])-1
    sites = [(t,i) for t in range(-radius,radius+1) for i in range(4)]
    def lower(k):
        return sum(lookup(part,k) for part in parts)
    def rung(t):
        return sum(row[abs(t)] for row in rungs) if abs(t)<=radius else F(0)
    def mass(k):
        return lower(k)+rung(k[0])
    def source(k):
        return int(k==(0,0))+sum(lower(j)*mass(shift(k,j)) for j in sites)
    def minimum(values):
        assert values and min(values)>=0
        return floor(min(values)*10**12)
    print("convolution in exact grid-squared units:",
          [[int(source((t,i))*grid**2) for i in range(3)]
           for t in range(max(radius+1,len(data["hits"][0])))])
    for parity in range(2):
        h = lambda k: lookup(parts[parity], k)
        r = lambda t: rungs[parity][abs(t)] if abs(t)<=radius else F(0)
        def lifted(k):
            return sum(h(v) for v in neighbours(k))+r(k[0])
        line = []
        for t in range(radius+1):
            checks = []
            for i in range(3):
                k = t,i
                if (t+i)%2==parity:
                    rhs = direct4*(source(k)+r(t))+through4*sum(lifted(e)-h(k) for e in neighbours(k))
                else:
                    rhs = x*lifted(k)
                checks.append(rhs-h(k))
            if t:
                same = [i for i in range(4) if (t+i)%2==parity]
                other = [i for i in range(4) if i not in same]
                rhs = direct2*(r(t-1)+r(t+1)+sum(h((t,i)) for i in same))
                rhs += through2*sum(lifted((t,i))-r(t) for i in other)
                checks.append(rhs-r(t))
            else:
                assert r(t)==0
            line.append(minimum(checks))
        print("child row slack, min at each section, floor in 1e-12:",parity,line)
    hit_n, hit_p = map(from_grid, data["hits"])
    def at(row,t):
        return row[abs(t)] if abs(t)<len(row) else F(0)
    hitchecks=[]
    for t in range(len(hit_n)):
        n1 = at(hit_n,t-1)+at(hit_n,t+1)
        p1 = at(hit_p,t-1)+at(hit_p,t+1)
        rhs = through4*(2*hit_n[t]+4*n1+at(hit_n,t-2)+at(hit_n,t+2))
        rhs += (direct2+2*through2)*hit_p[t]+through2*p1
        hitchecks.append(rhs-hit_n[t])
        if t:
            hitchecks.append((2*direct4+4*through4)*hit_n[t]+2*through4*n1+direct2*p1-hit_p[t])
    assert hit_p[0]==1
    print("first-visit row slack, floor in 1e-12:",[minimum([v]) for v in hitchecks])
    aa, ab, ba, bb = 12*through4,2*direct4+8*through4,direct2+4*through2,2*direct2
    det = (1-aa)*(1-bb)-ab*ba
    assert aa<1 and bb<1 and det>0
    saved = direct4*sum(source((t,i))*at(hit_n,t) for t in range(-2*radius,2*radius+1) for i in range(4))
    upper, gains = map(from_grid,[data["unpinned"],data["gains"]])
    H,B = from_grid(data["caps"])
    assert sum(map(lower,sites))<=H and sum(rung(t) for t in range(-radius,radius+1))<=B
    for typ,(first,second) in enumerate([(1+4*x,2*x),(F(0),F(1))]):
        assert direct4*(first*(1-bb)+second*ba) <= upper[typ]*det
        assert saved*(first*ab+second*(1-aa)) >= gains[typ]*det
        cap = [H,B][typ]
        assert upper[typ]*(1+H*(H+4*B))-gains[typ] <= cap
    print("first-visit weight, floor in 1e-9:",floor(saved*10**9))
    inv = quote(data["inverseRoots"])
    assert all(z>0 and z*z*v>=1 for z,v in zip(inv,(1-4*physical,1-4*physical**2,1+4*physical)))
    green = (inv[0]+2*inv[1]+inv[2])/4
    nearest = sum(comb(2*k+1,k)**2*physical**(2*k+1) for k in range(5))
    p = {k:v for k,v in zip((2,3,4),quote(data["rootPrices"]))}
    assert physical <= p[2] <= p[3] <= p[4] and 3*p[3]<1
    remainder_one = 1-4*physical**2-1/green-19*physical**4
    factor_one = susceptibility(1,beta**2*(beta+F(3,4))**2/96)
    assert 0<=factor_one*remainder_one<1
    assert physical*susceptibility(1,defect)<=p[2]*(1-factor_one*remainder_one)
    for k in (2,3,4):
        n4 = 3*k+k*(k-1)-2*int(k==4)
        remainder = 1-4*physical**2-1/green+(n4-22)*physical**4
        if k<4:
            m = 4-k
            a = F(13 if k==2 else 14,100)
            diag = green-2*m*a*nearest+m*a*a*(green+(m-1)*(green-1))
            assert diag>0
            remainder = min(remainder,1-k*physical**2-1/diag)
        cross = crossing[k]
        assert 0<=cross*remainder<1
        assert physical*susceptibility(k,defect) <= p[k]*(1-cross*remainder)
    S = dict(zip([(3,0),(4,0),(4,1),(4,2)],quote(data["sourcePrices"])))
    T = dict(zip([(3,4),(4,3),(4,4)],quote(data["stepPrices"])))
    for (k,n),val in S.items():
        t,u = p[k-1]*p[2],p[k-1]*p[3]
        assert p[k] <= val*(1+n*t/(1-t)+(k-n)*u/(1-u))
    for (k,j),val in T.items():
        assert p[j-1] <= val*p[j]*(1-p[k-1]*p[j-1])
    groups = [tuple(s) for s in data["rootSites"]]
    Z = F(data["far"],grid)
    z = dict(zip(groups,from_grid(data["near"])))
    delta = dict(zip(groups,from_grid(data["credits"])))
    far_delta = F(data["farCredit"],grid)
    def value(k):
        return F(0) if k==(0,0) else z.get(angle(k),Z)
    def discount(k):
        return delta.get(angle(k),far_delta)
    def circuit(k):
        return {(0,1):4,(1,0):6,(0,2):8,(1,1):8}.get(angle(k),10)
    def degree(k):
        return 3 if sum(angle(k))==1 else 4
    min_message = 1+(sum(map(mass,sites))-max(mass(k) for k in sites if k!=(0,0)))/2
    root_slack, deficits, count_rows = [], [], []
    assert min(z.values())>=F(1,4) and max(z.values())<=Z and min(delta.values())>=0
    assert far_delta>=max(delta.values())
    far = (2*radius+len(groups)+2,0)
    for k in [*groups,far]:
        free = [v for v in neighbours(k) if v!=(0,0)]
        one = sum(max(0,circuit(v)-(4 if v[0]!=k[0] else 6)) for v in free)
        two = sum(max(0,circuit(w)-(4 if w[0]!=v[0] else 6)-(0 if abs(w[0]-k[0])==2 else 2))
                  for v in free for w in neighbours(v) if w not in (k,(0,0)))
        t,i = angle(k)
        rectangles = 24-2*(max(0,3-t)*[2,1,0][i]+max(0,2-t)*[3,2,2][i])
        count_rows.append((circuit(k),one,two+rectangles))
        cycles = circuit(k)+physical*one+physical**2*(two+rectangles)+6*physical**3/(1-physical)
        assert discount(k)<=min_message*physical**5*cycles*(1+2*physical)/(1-6*physical**2)
        dep = degree(k)
        special = sum(degree(v)==3 for v in free)
        if k==far:
            deficit = 0
            rest = 4*T[4,4]*(Z+far_delta)
        else:
            deficit = sum(mass(j)*(Z-value(shift(k,j))) for j in sites)
            rest = sum(T[dep,degree(v)]*(value(v)+discount(v)) for v in free)
        deficits.append(int(deficit*grid**2))
        rhs = S[dep,special]*(1+2*(H+4*B)*Z-2*deficit+rest)
        root_slack.append(value(k)+discount(k)-rhs)
    print("root and far row slack, floor in 1e-12:",[minimum([v]) for v in root_slack])
    print("root deficits in exact grid-squared units:",deficits)
    print("circuit counts (four, one step, two steps plus rectangles):",count_rows)
    u,v=z[0,1],z[1,0]
    assert 1<=2*v/u<=3
    q=(2*u*(1+H)+8*v*B)/(1-H)
    allowance=finite_loss(beta,data["power"])
    assert q+allowance<1
    print("split edge",beta,"bulk",q,"square power",data["power"],"finite",allowance,
          "positive margin",1-q-allowance)
    smaller = F(13,25)
    ratio = smaller/beta
    direct_gain = ratio-ratio**2
    h_small = ratio**2*H+direct_gain*direct4
    b_small = ratio**2*B
    u_small,v_small = [ratio**2*item+direct_gain*p[3] for item in (u,v)]
    assert 1<=2*v_small/u_small<=3
    small_bulk = (2*u_small*(1+h_small)+8*v_small*b_small)/(1-h_small)
    error = finite_loss(smaller,24)
    assert small_bulk < F("0.99896") and small_bulk+error<1
    print("smaller square",smaller,"bulk",small_bulk,"power",24,"finite",error,
          "positive margin",1-small_bulk-error)
    if args.lean:
        write_lean(args.lean,data)
    guard()


if __name__ == "__main__":
    main()
