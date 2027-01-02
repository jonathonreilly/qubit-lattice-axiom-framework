"""Generate closed integer tests for the Gaussian block responses (Lean 4.36.0).

Usage: python3 -I -B gaussian_probes.py SCRATCH
The pinned Python solver only proposes witnesses. Every interior linear
equation, price and aggregate lower bound is tested in the generated files.
"""
from fractions import Fraction
from itertools import product
from math import lcm
from pathlib import Path
import runpy
import sys

here = Path(__file__).resolve().parent
scratch = Path(sys.argv[1])
solve = runpy.run_path(str(here.parent / "agy-ladder/verify_rung1_and_rung2.py"))["bareiss_solve_int"]
template = (here / "GaussianResponse.lean.in").read_text()
units = 10**6

def packed(name, values):
    encoded = [2*x if x >= 0 else -2*x-1 for x in values]
    bits = max(1, max(encoded).bit_length())
    out = f"def {name} (k : Nat) : Int :=\n  let word : Nat := match k/8 with\n"
    for k in range(0,len(values),8):
        word = sum(n << (i*bits) for i,n in enumerate(encoded[k:k+8]))
        out += f"    | {k//8} => {word}\n"
    return out + f"    | _ => 0\n  let z := (word >>> ({bits}*(k%8))) % {2**bits}\n" + (
        "  if z%2 == 0 then Int.ofNat (z/2) else Int.negSucc (z/2)\n")

def assertion(name, claim):
    return f"theorem {name} : {claim} := by decide +kernel\n#print axioms {name}\n"

def generate(name, width, side, pin):
    def shift(x, mu, step):
        pos = list(x)
        pos[mu] = (pos[mu]+step) % width
        return tuple(pos)

    def number(x, d, radix):
        v = 0
        for k in x:
            v = v*radix + k
        return 4*v + d

    def kind(e):
        x, mu = e
        return 4*(x[mu]%2) + sum(v%2 for i,v in enumerate(x) if i != mu)

    block = [(x,d) for x in product(range(side), repeat=4) for d in range(4)
             if side == 2 or x[d] < 2]
    ids = {e:i for i,e in enumerate(block)}
    count = len(block)
    h = [[0]*count for _ in block]
    ext = {}
    z = (1,)*4
    g = [int(x==z)-int(shift(x,d,1)==z) for x,d in block]
    scale = pin.denominator*64
    for x in product(range(width), repeat=4):
        for mu in range(4):
            for nu in range(mu+1,4):
                face = [((x,mu),1), ((shift(x,mu,1),nu),1),
                        ((shift(x,nu,1),mu),-1), ((x,nu),-1)]
                for e, s in face:
                    if e not in ids:
                        continue
                    i = ids[e]
                    for a, t in face:
                        if a in ids:
                            h[i][ids[a]] += scale*s*t
                        elif a[1] == 0 and tuple(sorted(a[0][1:])) == a[0][1:]:
                            if a not in ext:
                                ext[a] = [0]*count
                            ext[a][i] -= scale*s*t
    for i, (_,mu) in enumerate(block):
        for j, (_,nu) in enumerate(block):
            h[i][j] += scale*g[i]*g[j] + pin.numerator*(mu==nu)
    sources = sorted(ext)
    solved = solve(h, [[ext[e][i] for e in sources] for i in range(count)])
    header = (f"import Init\nnamespace AgyCheck.{name}\nset_option maxRecDepth 30000\n"
              "set_option maxHeartbeats 0\n" +
              f"def width := {width}\ndef side := {side}\ndef pinN := {pin.numerator}\n"
              f"def pinD := {pin.denominator}\n" + template + "\n")
    data = []
    for idx,e in enumerate(sources):
        src = number(*e, width)
        den = lcm(*(solved[i][idx].denominator for i in range(count)))
        nums = [int(row[idx]*den) for row in solved]
        padded = [0]*(4*side**4)
        for a,n in zip(block,nums):
            padded[number(*a,side)] = n
        trial = f"trial{idx}"
        body = packed(trial, padded)
        gd = sum(n*k for n,k in zip(nums,g))
        ps = [sum(n for n,(_,d) in zip(nums,block) if d==mu) for mu in range(4)]
        vec = "["+",".join(f"({n} : Int)" for n in ps)+"]"
        body += f"def ps{idx} (mu : Nat) := ({vec} : List Int)[mu]?.getD 0\n"
        body += assertion("gauge"+str(idx), f"gaugeDot {trial} = ({gd} : Int) ∧ " +
                          f"(List.range 4).all (fun mu => pinSum {trial} mu == ps{idx} mu) = true")
        for k in range(0,len(padded),16):
            n = min(16,len(padded)-k)
            body += assertion(f"equations{idx}_{k}", f"(List.range {n}).all (fun i => " +
                              f"rowOK {src} {den} {trial} ({gd} : Int) ps{idx} (i+{k})) = true")
        gi = sum(abs(v) for v,m in zip(nums,g) if m==0)
        star = sorted(v*m for v,m in zip(nums,g) if m!=0)
        assert len(star)==8
        costs = [gi, gi + sum(star[4:]) - sum(star[:4])]
        if side==2:
            costs += [sum(abs(v) for v,a in zip(nums,block) if kind(a)==c) for c in range(8)]
        costs = [v*units//den for v in costs]
        body += assertion("price"+str(idx), f"prices {den} {trial} = {costs}")
        (scratch/f"{name}W{idx:02d}.lean").write_text(header+body+f"end AgyCheck.{name}\n")
        data.append((src,costs))
    summary = header + f"def data : List (Nat × List Nat) := {data}\n"
    summary += assertion("distinctSources", "data.map Prod.fst |>.Nodup")
    summary += assertion("allCanonical", "data.all (fun x => canonical x.1) = true")
    summary += """
def cost (p : List Nat) (i : Nat) := p[i]?.getD 0
def total (k : Nat) := data.foldl (fun s (e,p) => s + multiplicity e * cost p k) 0
"""
    if width==4:
        mat = [[0]*8 for _ in range(8)]
        for e,(_,p) in zip(sources,data):
            x = e[0]
            mult = 4 if x[1]==x[3] else 12 if len(set(x[1:]))==2 else 24
            for c in range(8):
                mat[c][kind(e)] += mult*p[2+c]
        w = [1 if c%4!=3 else 0 for c in range(8)]
        for _ in range(80):
            z = [sum(a*b for a,b in zip(row,w))//(4 if c%4==0 else 12) if c%4!=3 else 0
                 for c,row in enumerate(mat)]
            w = [(v*10000+max(z)//2)//max(z) for v in z]
        summary += f"def weights : List Nat := {w}\n"
        summary += """
def cw (c : Nat) :=
  let val := data.foldl (fun s (e,p) => s + multiplicity e * cost p (2+c) * cost weights (kind e)) 0
  c%4 == 3 || (0 < cost weights c && 4*units*classSize c*cost weights c < val)
def column (c : Nat) : Bool :=
  let val := data.foldl (fun s (e,p) => s + if kind e == c then multiplicity e * cost p 1 else 0) 0
  47*units*classSize c < 10*val
"""
        summary += assertion("allRows", "(List.range 8).all cw = true")
        summary += assertion("oneColumn", "(List.range 8).any column = true")
    else:
        mult, lo, gi = (16,527,480) if side==2 else (54,550,528)
        summary += assertion("cover", f"100*total 1 > {lo}*4*{mult}*units ∧ 100*total 0 > {gi}*4*{mult}*units")
    (scratch/f"{name}Summary.lean").write_text(summary+f"end AgyCheck.{name}\n")
    print(name,len(sources),flush=True)

if __name__ == "__main__":
    for name,pin in [("Zero",0), ("Small",Fraction(3,20)), ("One",1), ("Ten",10)]:
        generate("Gaussian"+name,4,2,Fraction(pin))
    generate("CoverCell",6,2,Fraction(0))
    generate("CoverCube",6,3,Fraction(0))
