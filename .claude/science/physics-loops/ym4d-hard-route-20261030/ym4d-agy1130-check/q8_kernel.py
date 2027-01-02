"""Build the Q8 data module and its per-system Lean tests from q8-witness.json.
Usage: python3 -I q8_kernel.py SCRATCH
"""
from pathlib import Path
import json
import sys

here = Path(__file__).resolve().parent
scratch = Path(sys.argv[1])
db = json.loads((scratch/"q8-witness.json").read_text())
systems = db["systems"]
events = db["events"]
assert len(systems)==344 and len(events)==1252
D = 10**18

def pack(values,bits):
    assert all(0 <= v < 1<<bits for v in values)
    return sum(v<<(i*bits) for i,v in enumerate(values))

def assert_lean(name,claim):
    return f"theorem {name} : {claim} := by decide +kernel\n#print axioms {name}\n"

def table(name,rettype,items,default):
    return (f"def {name} : Nat → {rettype}\n" +
            "".join(f"  | {k} => {v}\n" for k,v in items) + f"  | _ => {default}\n")

def coords(e):
    return [e//(4*16**k)%16 for k in range(3,-1,-1)]
def encode(t,r,a,b,mu):
    return 4*(((t*16+r)*16+a)*16+b)+mu
def event_index(e):
    t,r,a,b = coords(e)
    return ((((t-3)*10 + r-3)*3+a-3)*3+b-3)*4 + e%4
def unit(mu):
    return 4*16**(3-mu)
def faces(e):
    mu = e%4
    base = e-mu
    return [[y+mu,y+unit(mu)+nu,y+unit(nu)+mu,y+nu] for nu in range(4) if nu!=mu
            for y in (base,base-unit(nu))]
def spokes(r):
    return ([f for t in range(4,12) for f in (encode(t,r,4,4,2),encode(t,r,4,4,3),
             encode(t,r,3,4,2),encode(t,r,4,3,3))]+[encode(3,r,4,4,0),encode(11,r,4,4,0)])

head = "import Init\nnamespace AgyCheck.Q8\nset_option maxRecDepth 40000\nset_option maxHeartbeats 0\n"
hull_lines = (here.parent/"agy-attack/CruxAttackAgy.lean").read_text().split("def hull04838 :")[1].split("def hullWitnesses04838")[0]
head += "def hull04838 :"+hull_lines
head += assert_lean("proposalHull", "hull04838 = ["+",".join(f"({x},{y})" for x,y in db["hull"])+"]")
for w in range(1,8):
    vals=db["widths"][str(w)]["costs"]
    head += table(f"c{w}","Nat",enumerate(pack(v,60) for v in vals),"0")
head += table("costWord","Nat → Nat",[(w,"c"+str(w)) for w in range(1,8)],"fun _ => 0")
head += "def childCost (w a k : Nat) := (costWord w a >>> (60*k)) % (2^60)\n"
head += table("shield","List Nat",[(w,db["widths"][str(w)]["shields"]) for w in range(1,8)],"[]")
groups = [[] for _ in systems]
codes=[0]*3600
for e,ax,i,n in events:
    k=event_index(e)
    assert codes[k]==0 and ax in (0,1) and systems[i]["root"]
    codes[k]= 1024*n+512*ax+i+1
    groups[i].append(e)
head += table("group","List Nat",[(j,v) for j,v in enumerate(groups) if v],"[]")
bits = max(codes).bit_length()
head += table("atlasWord","Nat",[(i//16,pack(codes[i:i+16],bits)) for i in range(0,3600,16)],"0")
head += f"def atlas (k : Nat) := (atlasWord (k/16) >>> ({bits}*(k%16))) % (2^{bits})\n"
head += (here/"Q8Core.lean.in").read_text()+"\n"
(scratch/"Q8Data.lean").write_text(head+"end AgyCheck.Q8\n")

prefix="import Q8Data\nopen AgyCheck.Q8\nset_option maxRecDepth 40000\nset_option maxHeartbeats 0\n"
summary=prefix+"namespace AgyCheck.Q8.Periodic\n"
summary += """
def covered (k : Nat) :=
  let e := eventAt k
  let code := atlas k
  let tag := code%512
  eventIndex e == k && (if isEvent e then 57 ≤ tag && tag ≤ 344 && (group (tag-1)).contains e else code == 0)
"""
sums = [0]*4
for i in range(0,3600,36):
    summary += assert_lean(f"events{i}",f"(List.range 36).all (fun j => covered ({i}+j)) = true")
    for d in range(4):
        ss = sum(codes[k]//1024 for k in range(i+d,i+36,4))
        sums[d]+=ss
        summary += assert_lean(f"pay{i}_{d}",f"(List.range 9).foldl (fun n j => n+atlas ({i+d}+4*j)/1024) 0 = {ss}")
# State the final comparison directly on the same per-slice values, with
# kernel-checked summands above. The aggregate formula below also reduces
# the entire atlas for each direction independently.
summary += """
def payment (d : Nat) := (List.range 900).foldl (fun n j => n + atlas (4*j+d)/1024) 0
"""
for d,v in enumerate(sums):
    factor,scale=(25,72*43) if d<2 else (1,128)
    summary+=assert_lean(f"direction{d}",f"payment {d} = {v} ∧ 1000*{factor}*{v} < 999*{scale}*priceScale")
for w in range(1,8):
    summary+=assert_lean(f"nestedShield{w}",f"(shield {w-1}).all (fun e => (shield {w}).contains (rowShift e 1)) = true")
(scratch/"Q8Summary.lean").write_text(summary+"end AgyCheck.Q8.Periodic\n")

for sid,spec in enumerate(systems):
    root,r=spec["root"],spec["row"]
    links,partner=spec["links"],spec["partners"]
    center=spokes(4+r if root else 4)
    kinds=[center.index(e) if e in center else 34 for e in links]
    child=[w for w in ([r,7-r] if root else [r-1]) if w]
    def extra(a,b):
        return sum(db["widths"][str(w)]["costs"][a][b] for w in child) if a<34 else 0
    shield=set()
    rows=[]
    for i,e in enumerate(links):
        shared=faces(e)
        ns={u for f in shared for u in f if u!=e}
        if partner[i]!=len(links):
            p,= [f for f in shared if links[partner[i]] in f]
            shield.update(set(p)-{e,links[partner[i]]})
        neigh=[j for j,v in enumerate(links) if v in ns and j!=partner[i]]
        ext=[(j,extra(kinds[i],b+1)) for j,b in enumerate(kinds) if b<34 and extra(kinds[i],b+1)]
        term=(43*D//25 if e%4<2 else D)+extra(kinds[i],0)
        rm=sum(1<<j for j,v in enumerate(spokes(3)) if v in ns)
        rows.append(f"⟨{neigh},{ext},{term},{rm}⟩")
    space=f"AgyCheck.Q8.System{sid:03d}"
    out=prefix+f"namespace {space}\n"
    out+=f"def geom : Geometry := ⟨{str(root).lower()}, {r}, {spec['pin']}, {links}, {partner}, {sorted(shield)}, {kinds}⟩\n"
    out+=table("rows","LocalRow",enumerate(rows),"⟨[],[],0,0⟩")
    out+=assert_lean("geometry",f"shapeOK {sid} geom = true")
    for i in range(0,len(links),4):
        out+=assert_lean(f"stencil{i}",f"(List.range {min(4,len(links)-i)}).all (fun j => rowAgrees geom (j+{i}) (rows (j+{i}))) = true")
    if not root:
        out+=assert_lean("companions",f"geom.shields.all (fun e => (shield {r}).contains e) = true")
    count=1 if root else 35
    assert set(map(int,spec["solutions"]))==set(range(count))
    zwords=[]
    wwords=[]
    for k in range(count):
        z,w=spec["solutions"][str(k)]
        zwords.append(pack(z,33))
        wwords.append(pack(w,60))
    out+=table("zword","Nat",enumerate(zwords),"0")+table("wword","Nat",enumerate(wwords),"0")
    for k in range(count):
        out+=assert_lean(f"solution{k}",f"witnessOK geom rows {k} (zword {k}) (wword {k}) = true")
    if root:
        for i in range(0,len(groups[sid]),4):
            out+=assert_lean(f"event{i}",f"(((group {sid}).drop {i}).take 4).all (checkEvent geom (wword 0) {sid}) = true")
    else:
        for a in range(34):
            if (a//4 if a<32 else 0 if a==32 else 7)==sid%8:
                out+=assert_lean(f"outputs{a}",f"childPays geom wword {a} = true")
    (scratch/f"Q8Sys{sid:03d}.lean").write_text(out+f"end {space}\n")
