"""Propose Dirichlet witnesses for the 16 tree-gauge cell blocks.
Run after make_probes.py, with python3 -I -B global_cells.py SCRATCH.
"""
from math import lcm
from pathlib import Path
import runpy
import sys

here = Path(__file__).resolve().parent
scratch = Path(sys.argv[1])
helper = runpy.run_path(str(here / "gaussian_probes.py"))
solve, packed, assertion = [helper[n] for n in ("solve", "packed", "assertion")]

def step(x,d,n):
    stride = 4**(3-d)
    v = x//stride%4
    return x + (((v+n)%4)-v)*stride

def cell(e):
    x = e//4
    return sum((x//(4**k)%4//2)*(2**k) for k in range(4))

def offset(e):
    x = e//4
    return 4*sum((x//(4**k)%2)*(2**k) for k in range(4)) + e%4

def component(x,parents):
    while parents[x]!=x:
        x = parents[x]
    return x

parents = list(range(256))
tree = set()
for parity in range(2):
    for e in range(1024):
        x,d = divmod(e,4)
        if x//(4**(3-d))%2 != parity:
            continue
        a,b = component(x,parents),component(step(x,d,1),parents)
        if a!=b:
            tree.add(e)
            parents[a]=b
assert len(tree)==255

curl = [{} for _ in range(1024)]
for x in range(256):
    for m in range(4):
        for n in range(m+1,4):
            face = [(4*x+m,1),(4*step(x,m,1)+n,1),(4*step(x,n,1)+m,-1),(4*x+n,-1)]
            for e,s in face:
                for f,t in face:
                    curl[e][f] = curl[e].get(f,0)+s*t
responses={}
for c in range(16):
    inner = [e for e in range(1024) if e not in tree and cell(e)==c]
    outer = sorted({f for e in inner for f in curl[e] if cell(f)!=c and f not in tree})
    hb = [[curl[e].get(f,0) for f in inner] for e in inner]
    rhs = [[-curl[e].get(f,0) for f in outer] for e in inner]
    ans = solve(hb,rhs)
    for row,e in zip(ans,inner):
        responses[e] = dict(zip(outer,row))
# Obtain a positive trial weight from an entrywise lower integer matrix.
# The kernel later verifies the physical lower response on EACH row.
lower = {e:[(f,(abs(v.numerator)*10**6)//v.denominator) for f,v in row.items() if v]
         for e,row in responses.items()}
weights = [int(e not in tree) for e in range(1024)]
for _ in range(120):
    new = {e:sum(weights[f]*n for f,n in row) for e,row in lower.items()}
    mx = max(new.values())
    weights = [max(1,(10000*new[e]+mx//2)//mx) if e in new else 0 for e in range(1024)]

tr = (scratch/"TreeResponse.lean").read_text()
tree_lookup = tr[tr.index("def weightAt "):tr.index("def levelAt ")]
geometry = (here/"GaussianResponse.lean.in").read_text()
curl_lean = geometry[geometry.index("def applyCurl"):geometry.index("-- A signed integer vector")]
header = ("import Init\nnamespace AgyCheck.GlobalCell\nset_option maxRecDepth 30000\n"
          "set_option maxHeartbeats 0\n" +tree_lookup+packed("mass", weights)+
          "def width := 4\n" +geometry[geometry.index("def coord"):geometry.index("def inBlock")]
          +curl_lean+"""
def cellNo (e : Nat) :=
  let x := e/4
  ((coord 4 x 0/2*2+coord 4 x 1/2)*2+coord 4 x 2/2)*2 + coord 4 x 3/2
def localId (e : Nat) :=
  let x := e/4
  4*(((coord 4 x 0%2*2+coord 4 x 1%2)*2+coord 4 x 2%2)*2+coord 4 x 3%2) + e%4
def imageAt (c k : Nat) :=
  let x := k/4
  let b (mu : Nat) := 2*coord 2 c mu + coord 2 x mu
  4*(((b 0*4+b 1)*4+b 2)*4+b 3) + k%4
def field (c den mask : Nat) (trial : Nat → Int) (e : Nat) :=
  if cellNo e == c then trial (localId e)
  else (den : Int) * (if mask.testBit e then mass e else -(mass e))
def localEq (c den mask : Nat) (trial : Nat → Int) (k : Nat) :=
  let e := imageAt c k
  if weightAt e == 0 then trial k == 0 else applyCurl (field c den mask trial) e == 0
""")
summary = header
for i in range(0,1024,32):
    summary += assertion(f"weights{i}", f"(List.range 32).all (fun k => let e := k+{i}; " +
                         "(weightAt e == 0 && mass e == 0) || (weightAt e > 0 && mass e > 0)) = true")
(scratch/"GlobalWeights.lean").write_text(summary+"end AgyCheck.GlobalCell\n")
for c in range(16):
    inner = [e for e in responses if cell(e)==c]
    todo = set(inner)
    body = header
    certs = []
    while todo:
        target = min(todo)
        mask = sum(1<<j for j,u in responses[target].items() if u>0)
        actual = []
        for e in inner:
            x = sum(v*(weights[j] if mask & (1<<j) else -weights[j]) for j,v in responses[e].items())
            actual.append(x)
        den = lcm(*(x.denominator for x in actual))
        trial = [0]*64
        hits = []
        for e,x in zip(inner,actual):
            trial[offset(e)] = int(den*x)
            if e in todo and 2*abs(x)>9*weights[e]:
                hits.append(e)
        assert target in hits
        todo.difference_update(hits)
        fn = f"trial{target}"
        body += packed(fn,trial)
        for k in range(0,64,16):
            body += assertion(f"eq{target}_{k}", f"(List.range 16).all (fun j => localEq {c} {den} " +
                              f"{mask} {fn} (j+{k})) = true")
        kk = [offset(e) for e in hits]
        body += assertion(f"hit{target}", f"({kk} : List Nat).all (fun k => " +
                          f"2*({fn} k).natAbs > 9*{den}*(mass (imageAt {c} k)).natAbs) = true")
        certs.extend(kk)
    body += assertion("covered", f"(List.range 64).all (fun k => (weightAt (imageAt {c} k) == 0 || " +
                      f"({certs} : List Nat).contains k)) = true")
    (scratch/f"GlobalCell{c:02d}.lean").write_text(body+"end AgyCheck.GlobalCell\n")
    print(c,len(inner),flush=True)
