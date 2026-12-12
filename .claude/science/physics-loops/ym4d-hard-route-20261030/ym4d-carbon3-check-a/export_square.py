"""Export untrusted integer witnesses from Carbon's pinned Section 6 proposer."""
import argparse
from fractions import Fraction
from pathlib import Path
import json


def literal(n):
    return hex(n)


def array(vals):
    return "#[" + ",".join(map(literal, vals)) + "]"


def pack(vals, bits):
    assert all(0 <= v < (1 << bits) for v in vals)
    return sum(v << (bits * i) for i, v in enumerate(vals))


def scaled(v):
    n = v * 10**8
    assert n.denominator == 1
    return int(n)


class Export:
    def __init__(self, n, work):
        self.n = n
        self.sp = 4*n + 2
        self.size = self.sp + 2*n
        self.work = work
        self.children = {}
        self.roots = {}
        self.slices = {}
        self.key = None
        self.cases = []

    def idx(self, link):
        (x, y, z, t), d = link
        if d in (2, 3):
            return 4*x + (d-2) + (2 if min(z, t) < 0 else 0)
        if d == 0:
            return 4*self.n + int(x >= 0)
        base = self.r if self.root else 0
        return self.sp + x + (0 if y < base else self.n)

    def start(self, root, r, pin):
        self.end()
        self.root, self.r = root, r
        self.pin = self.idx(pin)
        self.key = (root, r, self.pin)
        self.cases.append(self.key)
        self.col = 0
        self.g = [0]*self.size
        self.w = [0]*self.size
        self.v = [[0]*self.size for _ in range(2)]
        self.choice = [0]*self.size

    def rhs(self, links, neighbors, choice, data, w, v, g):
        ids = list(map(self.idx, links))
        self.ids = ids
        self.neigh = {i: sorted(ids[k] for k in neighbors[j]) for j,i in enumerate(ids)}
        off = 192*self.col
        for j, idx in enumerate(ids):
            self.w[idx] += scaled(w[j]) << off
            self.choice[idx] = choice[j]
            self.g[idx] += scaled(g[j]*10**8) << off
        for p in range(2):
            for j, loc in enumerate(data[p]["r_list"]):
                self.v[p][ids[loc]] += scaled(v[p][j]) << off
        self.col += 1

    def end(self):
        if self.key is None:
            return
        n, sp = self.n, self.sp
        assert self.col == (2 if self.root else sp+2)
        if self.root:
            self.roots[self.r,self.pin] = pack([w >> 192 for w in self.w], 40)
        else:
            for a in range(sp):
                t = a//4 if a < 4*n else (0 if a == 4*n else n-1)
                if self.pin == sp+t:
                    self.children[self.r,a] = self.w[a]
        self.write_system()
        self.key = None

    def write_system(self):
        n = self.n
        name = f"Case{n}{'R' if self.root else 'C'}_{self.r}_{self.pin}"
        vn = 173000000 if n == 8 else 181000000
        with (self.work / (name + ".lean")).open("w") as out:
            print(f"import Data{n}\nopen SquareCheck Table{n}\nnamespace {name}", file=out)
            print("set_option maxRecDepth 100000\nset_option maxHeartbeats 0", file=out)
            print("def z : Nat → SiteData", file=out)
            for i in self.ids:
                word = ",".join(literal(v) for v in [self.w[i], self.v[0][i], self.v[1][i], self.g[i]])
                leaf_count = []
                for p in (0,1):
                    leaf_count.append(sum(j < 4*n and (j//4+j%4)%2 == p for j in self.neigh[i]))
                print(f"  | {i} => ⟨{word},{self.choice[i]},{self.neigh[i]},{leaf_count[0]},{leaf_count[1]}⟩", file=out)
            print("  | _ => default", file=out)
            check = (f"siteProof {n} {str(self.root).lower()} {self.r} {self.pin} price{n}"
                     f" child (rootPayment root {self.r} {self.pin}) {vn} z")
            print(f"def check := {check}", file=out)
            for start in range(0,self.size,4):
                print(f"theorem group{start} : (List.range {min(4,self.size-start)}).all "
                      f"(fun j => check ({start}+j)) = true := by decide +kernel", file=out)
                print(f"#print axioms group{start}", file=out)
            print(f"end {name}", file=out)

    def event(self, link, cost):
        (x,y,z,t),d = link
        i = (((x+1)*(self.n+2) + y+1)*3 + z+1)*3+t+1
        assert 0 <= i < 9*(self.n+2)**2
        self.slices[d,i//9] = self.slices.get((d,i//9), 0) + scaled(cost)

    def tables(self):
        self.end()
        n, sp = self.n, self.sp
        root_pins = [(r,i) for r in range(n) for i in range(self.size)
                     if i < sp or (r == 0 and i < sp+n) or (r == n-1 and i >= sp+n)]
        expected = {(False,w,sp+t) for w in range(1,n) for t in range(n)} | {
                    (True,r,pin) for r,pin in root_pins}
        assert len(self.cases) == len(expected) and set(self.cases) == expected
        with (self.work / f"Data{n}.lean").open("w") as out:
            print(f"import Prices\nopen SquareCheck\nnamespace Table{n}", file=out)
            for w in range(1,n):
                print(f"def c{w} : Vec := " + array(self.children[w,a] for a in range(sp)), file=out)
            print("def child : ChildTable\n", file=out)
            for w in range(1,n):
                print(f"  | {w}, a => c{w}[a]!", file=out)
            print("  | _, _ => 0", file=out)
            for r in range(n):
                print(f"def r{r} : Vec := " + array(self.roots.get((r,a),0) for a in range(self.size)), file=out)
            print("def root : RootTable\n", file=out)
            for r in range(n):
                print(f"  | {r}, a => r{r}[a]!", file=out)
            print("  | _, _ => 0", file=out)
            ns = (n+2)**2
            for d in range(4):
                print(f"def pay{d} : Vec := " + array(self.slices.get((d,j),0) for j in range(ns)), file=out)
            print(f"end Table{n}", file=out)
        # One file per axial section, nine candidates per transverse base pair.
        for x in range(n+2):
            with (self.work / f"Cover{n}_{x}.lean").open("w") as out:
                print(f"import Data{n}\nopen SquareCheck Table{n}\nnamespace Cover{n}_{x}", file=out)
                print("set_option maxRecDepth 100000\nset_option maxHeartbeats 0", file=out)
                for y in range(n+2):
                    j = (n+2)*x+y
                    for d in range(4):
                        print(f"theorem batch{y}_{d} : eventSlice {n} root {d} {9*j} 9 = some pay{d}[{j}]!"
                              " := by decide +kernel", file=out)
                        print(f"#print axioms batch{y}_{d}", file=out)
                print(f"end Cover{n}_{x}", file=out)
        num,den = ((398590533,400000000) if n == 8 else (3575162633,3600000000))
        with (self.work / f"Total{n}.lean").open("w") as out:
            print(f"import Data{n}\nopen SquareCheck Table{n}\nnamespace Total{n}", file=out)
            for d in range(4):
                # n_mu * v_mu in hundredths.
                nvw = n*(n+1)*(173 if n == 8 else 181) if d < 2 else 200*n*n
                print(f"theorem direction{d} : pay{d}.size = {(n+2)**2} ∧ "
                      f"100 * pay{d}.foldl (·+·) 0 * {den} ≤ F * {nvw} * {num} := by decide +kernel",file=out)
                print(f"#print axioms direction{d}", file=out)
            print(f"end Total{n}", file=out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scratch", type=Path)
    parser.add_argument("n", type=int, choices=(8,12))
    args = parser.parse_args()
    lane = Path(__file__).resolve().parent.parent
    src = (lane / "carbon3/crux3_verify_sec6_strong_band.py").read_text()
    e = Export(args.n, args.scratch)
    patches = {
        "            return w_up": "            export.rhs(free_vars, row_nbr, pi_choice, par_data, w_up, v_hats, g_vec)\n            return w_up",
        "            v_idx, certify_rhs = prepare_row_solver(free_vars, r_child_sp)":
            "            export.start(False, w, pin_rg)\n            v_idx, certify_rhs = prepare_row_solver(free_vars, r_child_sp)",
        "        v_idx, certify_rhs = prepare_row_solver(free_vars, r_child_sp)\n        w_root":
            "        export.start(True, r0, pin_c)\n        v_idx, certify_rhs = prepare_row_solver(free_vars, r_child_sp)\n        w_root",
        "        sums_d[e_ev[1]] += best": "        export.event(e_ev, best)\n        sums_d[e_ev[1]] += best",
    }
    for old,new in patches.items():
        assert src.count(old) == 1
        src = src.replace(old,new)
    namespace = {"export": e, "__name__": "proposer"}
    exec(compile(src, "CarbonSection6", "exec"), namespace)
    n = args.n
    b,v,cap = (Fraction(123,250),Fraction(173,100),Fraction(997,1000)) if n == 8 else (
               Fraction(1,2),Fraction(181,100),Fraction(497,500))
    out = namespace["certify_square_alternating_star"](n,b,v,cap)
    e.tables()
    print(json.dumps({k:val for k,val in out.items() if k != "price_meta"}))


if __name__ == "__main__":
    main()
