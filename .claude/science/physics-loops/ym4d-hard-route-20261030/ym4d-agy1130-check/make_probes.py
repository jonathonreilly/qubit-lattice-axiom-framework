"""Build small Lean replays from the pinned agy sources in a private scratch directory.

Usage: python3 -I make_probes.py SCRATCH. Run the generated .lean files with
Lean 4.36.0. No source input is modified.
"""
import ast
import json
from pathlib import Path
import re
import sys

lane = Path(__file__).resolve().parents[1]
scratch = Path(sys.argv[1]).resolve()
ladder = (lane / "agy-ladder/CruxLadderAgy.lean").read_text()
attack = (lane / "agy-attack/CruxAttackAgy.lean").read_text()

def theorem(name, assertion):
    return f"\ntheorem {name} : {assertion} := by decide +kernel\n#print axioms {name}\n"

# Replay the failing predicate first, then change only the two missing units.
strip = ladder.split("def nMat31")[0]
for which in ["0468", "0472"]:
    strip += theorem("original" + which, f"checkStrip3Type cert{which} = false")
checker = strip[strip.index("def checkStrip3Type"):strip.index("def cert0468")]
assert checker.count("(10 * c.zMax * xD)") == 2
strip += checker.replace("def checkStrip3Type", "def checkStripUnits").replace(
    "(10 * c.zMax * xD)", "(10 * c.zMax * xD * D)")
for which in ["0468", "0472"]:
    strip += theorem("fixed" + which, f"checkStripUnits cert{which} = true")
(scratch / "Strip.lean").write_text(strip + "\nend CruxLadderAgy\n")

# Destructure tuple arguments directly. This fixes Lean 4.36 layout in all
# five inline match alternatives without changing the body of a check.
attack, layouts = re.subn(r"fun (\w+) => match \1 with \| (\([^()]+\)) =>", r"fun \2 =>", attack)
assert layouts == 5
attack, inner_layouts = re.subn(
    r"fun (\w+) (\w+) =>\s*match \2 with \| (\([^()]+\)) =>", r"fun \1 \3 =>", attack)
assert inner_layouts == 2
checks = [("strip1L04735OK", "SmallStrip"), ("front1ExitAndRow1912ClosureOK", "Exit"),
          ("front2Lc2StarRgEntryOK", "RG"), ("front3WittenAnd49LassosOK", "Lasso")]
for predicate, name in checks:
    start = attack.index("def " + predicate + " :")
    end = attack.index("\n\n", attack.index("\n  ", start))
    prefix = attack[:end]
    body = theorem("replay" + name, predicate + " = true")
    (scratch / (name + ".lean")).write_text(prefix + body + "\nend CruxAttackAgy\n")

# The layout error in this predicate is local. Check it without the other fronts.
ell = attack[attack.index("def allEllSubintervals"):attack.index("-- Component & Master")]
prefix = attack[:attack.index("-- Part 1: Attack Front 1")]
(scratch / "Flux.lean").write_text(prefix + ell + theorem("replayFlux", "checkAllEllSubivsOK = true")
                                   + "\nend CruxAttackAgy\n")

# Cross-file identities and the margin needed in (21). Keep the original
# literals and both independent formula paths visible to the kernel.
old = (lane / "agy-crux/StrongEdgeAgy.lean").read_text()
old = old[:old.index("structure FiniteBudget")]
margin = """1000 * ((kickNNum * (scale + hsTotal) + 2 * kickPNum * bTotal) * epsDen +
    wCommonDen * (scale - hsTotal) * epsNum) < 999 * wCommonDen * (scale - hsTotal) * epsDen"""
bulk = old + theorem("pairMargin", margin) + "\nend StrongEdge.AgyBulk5065\n"
bulk += attack[attack.index("namespace CruxAttackAgy"):attack.index("def front2Lc2StarRgEntryOK")]
bulk += theorem("samePrices", "s2Table5065Ref = StrongEdge.AgyBulk5065.s2Table")
bulk += theorem("allPrices", """(List.range 64).all (fun q =>
    let (ok, a, b) := s2BinHi36 1013 2000 q (10 ^ 15)
    ok && (a, b) == getPairAt s2Table5065Ref q) = true""")
bulk += theorem("allWitnesses", """hullWitnesses04838.map (·.1) = List.range 64 ∧
    hullWitnesses04838.all (fun (_, a, b, _) => a < hull04838.length && b < hull04838.length) = true""")
(scratch / "Bulk.lean").write_text(bulk + "\nend CruxAttackAgy\n")

# Enumerate candidate bases and their six incident faces. The original
# verifier prices the count; it does not reconstruct it in its Lean predicate.
buf = attack[:attack.index("def isTargetC0")]
buf += """
def bufferCandidates : List DirEdge4 :=
  (List.range 4).flatMap fun i => (List.range 4).flatMap fun j =>
  (List.range 4).flatMap fun k => (List.range 4).flatMap fun l =>
  (List.range 4).map fun mu => ⟨⟨i+1, j+1, k+1, l+1⟩, mu, true⟩

def inBuffer (e : DirEdge4) : Bool :=
  !inCube23 e.base && !inForestF e && (List.range 4).any (fun nu =>
    nu != e.mu && [e.base, stepV4 e.base nu false].any (fun z =>
      (plaqBdry z e.mu nu true).any (fun a => inCube23 a.base && !inForestF a)))
"""
buf += theorem("buffer209", "(bufferCandidates.filter inBuffer).length = 209")
(scratch / "Buffer.lean").write_text(buf + "\nend CruxAttackAgy\n")

# Test the strict six-decimal inequalities separately from the exit margin.
small = (scratch / "SmallStrip.lean").read_text().split("theorem replaySmallStrip")[0]
before, body = small.split("def strip1L04735OK : Bool :=\n")
body = body[:body.index("  natLt (1732 * 1732)")]
body = body.replace("(9995 * aD * den17)", "(979190 * aD * den17)").replace(
    "(10000 * (aN * tauNum", "(1000000 * (aN * tauNum")
for name, pred in [("printedAlpha", "natLt (aNn * 1000000) (974858 * aDn) && natLt (aNp * 1000000) (974858 * aDp)"),
                   ("printedQ", "q17OK aNn aDn && q17OK aNp aDp")]:
    before += "def " + name + " : Bool :=\n" + body + "  " + pred + "\n"
    before += theorem(name + "True", name + " = true")
(scratch / "Decimals.lean").write_text(before + "\nend CruxAttackAgy\n")

# Check both RG incidence matrices by enumerating faces directly from each
# output link on the infinite lattice, instead of quotienting a 6^4 torus.
cell = attack[:attack.index("def growTreeReach")]
cell += ladder[ladder.index("def nMat31"):ladder.index("def uVec31")]
cell += (Path(__file__).with_name("CellIncidence.lean.in")).read_text()
cell += theorem("orbitCount", "survivors.length = 31 ∧ (cellEdges.filter starEdge).length = 14")
for i in range(31):
    cell += theorem("fiberRow" + str(i), f"rowOK {i} = true")
for i in range(4):
    cell += theorem("coarseRow" + str(i), f"bridgeRowOK {i} = true")
(scratch / "Cell.lean").write_text(cell + "\nend CruxAttackAgy\n")

# Split the ladder at independent assertions to avoid the original 769-row
# literal and its deep index reductions in the aggregate proof.
start = ladder.index("def m1Sparse769")
rung12 = ladder[:start].replace("(10 * c.zMax * xD)", "(10 * c.zMax * xD * D)")
rung12 += theorem("rungOneA", "rung1aExitBallsOK = true")
rung12 += theorem("rungOneBC", "rung1bcRgAndCeilingOK = true")
(scratch / "Rung12.lean").write_text(rung12 + "\nend CruxLadderAgy\n")

# Rebuild the actual 186 faces, then use just the link order of the published
# peeling schedule. Repeated identical restricted faces retain multiplicity.
peel = cell[:cell.index("def rowOK (i")]
peel += ladder[ladder.index("def peelLinks62"):ladder.index("def verifyPeelSchedule")]
peel += """
def allCellFaces : List (List DirEdge4) :=
  (List.range 81).flatMap fun i =>
    let z := Vtx4.mk (3+i/27) (3+i/9%3) (3+i/3%3) (3+i%3)
    (List.range 4).flatMap fun mu =>
      ((List.range 4).filter (mu < ·)).map fun nu => plaqBdry z mu nu true

def inside (e : DirEdge4) : Bool :=
  [e.base.x0,e.base.x1,e.base.x2,e.base.x3].all fun n => n == 4 || n == 5

def blockFaces := allCellFaces.filter (fun p => p.any inside)
def residualFaces := (blockFaces.filter fun p => !p.any (isSame ⟨⟨5,5,5,3⟩,3,true⟩)).map
  (fun p => (p.filter inside).map cellId)

def peelPhysical : List Nat → List (List Nat) → Bool
  | [], fs => fs.isEmpty
  | k :: ks, fs => fs.any (·.contains k) && peelPhysical ks (fs.filter (fun p => !p.contains k))

def loadForest : List (Vtx4 × Nat) → Vtx4 → Nat → Nat
  | _, _, 0 => 0
  | edges, v, n+1 =>
    edges.foldl (fun s (u,mu) =>
      if vtxEq u v then s + (5-n) + loadForest edges (stepV4 u mu true) n else s) 0
"""
# Each term counts depth in the corresponding root subtree, including the
# child reached by that root edge. Descendant edges have subsets of that load.
peel += theorem("forestLoad", """(List.range 4).all (fun mu =>
    1 + loadForest treeEdges15 (stepV4 ⟨2,2,2,2⟩ mu true) 4 ≤ 15) = true""")
peel += theorem("peelActual", """blockFaces.length = 192 ∧ residualFaces.length = 186 ∧
    peelLinks62.length = 62 ∧ peelPhysical peelLinks62 residualFaces = true""")
(scratch / "Peel.lean").write_text(peel + "\nend CruxAttackAgy\n")
(scratch / "AttackAll.lean").write_text(attack)

# Isolate the bypass Boolean so that failure elsewhere cannot introduce sorryAx.
rungs = ladder[:start] + ladder[ladder.index("def rung3And4BypassOK"):ladder.index("-- Component & Master")]
rungs += theorem("rung34", "rung3And4BypassOK = true")
(scratch / "Rungs.lean").write_text(rungs + "\nend CruxLadderAgy\n")

# Check that reducing the face bases modulo a period >= 4 cannot coalesce
# two different, equally oriented lasso faces.
local = (scratch / "Lasso.lean").read_text().split("theorem replayLasso")[0]
local += theorem("faceBox", """lassoRecords45.all (fun (_,ls) => ls.all (fun (_,z,_,_,_) =>
  [z.x0,z.x1,z.x2,z.x3].all (fun n => 2 ≤ n && n ≤ 4))) = true""")
(scratch / "LassoBox.lean").write_text(local + "\nend CruxAttackAgy\n")

# The six-decimal headroom in the two RG quotations.
rg = (scratch / "RG.lean").read_text()
rg = rg.replace("20 * sumRows kc wInt31 rowDen31 mShellNum31", "1000000 * sumRows kc wInt31 rowDen31 mShellNum31")
rg = rg.replace("7 * wk * dPf", "346073 * wk * dPf")
rg = rg.replace("1571 * (dir12 +", "1571000 * (dir12 +").replace("955 * (10 ^ 12)", "954272 * (10 ^ 12)")
(scratch / "RgDigits.lean").write_text(rg)

# Lift the 769 printed weights to the fine torus. The kernel checks this
# tree against the specified greedy ordering, then prices actual face neighbors.
wv = ast.literal_eval(ladder.split("def w1Vec769 : List Nat :=")[1].split("def verifySparseCwRows")[0].strip())
assert len(wv) == 769 and min(wv) > 0
parent = list(range(256))
def representative(x):
    while parent[x] != x:
        x = parent[x]
    return x

tree_edges = set()
for parity in range(2):
    for e in range(1024):
        x, mu = divmod(e, 4)
        stride = 4 ** (3-mu)
        bit = x // stride % 4
        if bit % 2 != parity:
            continue
        y = x + ((bit+1) % 4 - bit)*stride
        a, b = representative(x), representative(y)
        if a != b:
            parent[a] = b
            tree_edges.add(e)
weights = iter(wv)
ordered = [0 if e in tree_edges else next(weights) for e in range(1024)]
assert len(tree_edges) == 255 and next(weights, None) is None
tr = "import Init\nnamespace AgyCheck.Tree\n"
neighbors = [[] for _ in range(256)]
for e in tree_edges:
    x, mu = divmod(e, 4)
    stride = 4 ** (3-mu)
    coord = x//stride%4
    y = x + (((coord+1)%4)-coord)*stride
    neighbors[x].append((y,e))
    neighbors[y].append((x,e))
level = {0: 0}
parent_edge = {0: 1024}
queue = [0]
for x in queue:
    for y,e in neighbors[x]:
        if y not in level:
            level[y] = level[x] + 1
            parent_edge[y] = e
            queue.append(y)

for name, seq in [("weightAt", ordered), ("levelAt", [level[i] for i in range(256)]),
                  ("parentEdge", [parent_edge[i] for i in range(256)])]:
    bits = max(seq).bit_length()
    tr += f"def {name} (e : Nat) : Nat :=\n  let block : Nat := match e/32 with\n"
    for i in range(len(seq)//32):
        word = sum(v << (j*bits) for j,v in enumerate(seq[i*32:i*32+32]))
        tr += f"    | {i} => {word}\n"
    tr += f"    | _ => 0\n  (block >>> ((e%32)*{bits})) % {2**bits}\n"
tr += (Path(__file__).with_name("TreeResponse.lean.in")).read_text()
tr += "set_option maxRecDepth 100000\nset_option maxHeartbeats 0\n"
for name, pred, count in [("parent", "parentOK", 256), ("tree", "treeOK", 1024), ("price", "adjRow", 1024)]:
    for i in range(count//32):
        tr += theorem(f"{name}{i}", f"(List.range 32).all (fun j => {pred} ({32*i}+j)) = true")
(scratch / "TreeResponse.lean").write_text(tr + "\nend AgyCheck.Tree\n")

head = small[:small.index("def strip1L04735OK")]
head += """
def tileBracket (n d lo hi : Nat) : Bool :=
  let (ok1,l1,h1) := besselIv36 1 n d
  let (ok2,l2,h2) := besselIv36 2 n d
  ok1 && ok2 && 0 < l1 && lo * h1^4 < 4000000 * l2^4 && 4000000 * h2^4 < hi * l1^4
"""
head += theorem("tileWindows", "tileBracket 11 25 567 568 && tileBracket 3 5 1908 1909 = true")
(scratch / "Tile.lean").write_text(head + "\nend CruxAttackAgy\n")
rows = cell[:cell.index("def rowOK (i")]
rows += """
def neighborBridges (e : DirEdge4) :=
  ((incident e).flatMap fun p => p.filter (fun v => !(isSame e v) && inBridgeF v)).length
"""
rows += theorem("bareBridges", """(cellEdges.filter (fun e => !inForestF e)).all
  (fun e => if inBridgeF e then neighborBridges e == 3 else neighborBridges e ≤ 3) = true""")
(scratch / "RawCell.lean").write_text(rows + "\nend CruxAttackAgy\n")

# Test the printed sparse rows in small batches; compare each dot product
# to its own printed weight. TreeResponse verifies the geometric claim by
# a separate, direct sum on physical faces.
sparse_end = ladder.index("def w1Vec769")
sparse_rows = [s.strip().rstrip(",") for s in ladder[start:sparse_end].splitlines()
               if s.strip().startswith("[(")]
assert len(sparse_rows) == 769
sparse = ladder[:start]
sparse += ladder[ladder.index("def rung2ObstructionsOK"):ladder.index("  Nat.beq (listLen m1Sparse769)")].replace(
    "def rung2ObstructionsOK", "def rung2SmallOK").rstrip().removesuffix("&&").rstrip() + "\n"
sparse += theorem("rungTwoSmall", "rung2SmallOK = true")
sparse += "def sparseWeight (i : Nat) : Nat :=\n  let block : Nat := match i/32 with\n"
bits = max(wv).bit_length()
for i in range(0,len(wv),32):
    word = sum(v << (j*bits) for j,v in enumerate(wv[i:i+32]))
    sparse += f"    | {i//32} => {word}\n"
sparse += f"    | _ => 0\n  (block >>> ((i%32)*{bits})) % {2**bits}\n"
sparse += """
def printedRow (i : Nat) (row : List (Nat × Nat)) : Bool :=
  let w := sparseWeight i
  0 < w && 72*w < 5*row.foldl (fun a x => a + x.2*sparseWeight x.1) 0
"""
for i in range(0,769,16):
    rows = sparse_rows[i:i+16]
    sparse += f"def printed{i} : List (List (Nat × Nat)) := [\n" + ",\n".join(rows) + "]\n"
    sparse += theorem("sparse" + str(i), f"(printed{i}.zipIdx {i}).all (fun (r,j) => printedRow j r) = true")
(scratch / "Sparse.lean").write_text(sparse + "\nend CruxLadderAgy\n")

# Check all five auxiliary RG prices with new integer supersolutions. Only
# the proposer reads the JSON stencils; the tests enumerate physical kicks.
rg_data = json.loads((lane/"agy-attack/front1_and_front2_certificates.json").read_text())["front2_lc2_star_entry"]
scan = cell[:cell.index("def rowOK (i")] + """
def scScale := 10^10

def windowRow (b d i : Nat) (z : List Nat) : Bool := Id.run do
  let some e := survivors[i]? | return false
  let values := (survivors.zip z).map (fun (u,v) => (cellId u,v))
  let bridges := (cellEdges.filter inBridgeF).map cellId
  let terms := (kicks e).foldl (fun acc (kind,dist,id) =>
    let v := if bridges.contains id then scScale else (values.lookup id).getD 0
    let price := if kind == 0 then 4*b*d else if kind == 1 then 5*b*b else b*b
    acc + (if dist == 0 then 100 else 101)*price*v) 0
  let m := ((incident e).filter (fun p => p.any starEdge)).length
  return m*b*b < 16*d*d && terms ≤ 100*(16*d*d-m*b*b)*(z[i]?.getD 0)

def windowScore (b d lim : Nat) (z : List Nat) : Bool := Id.run do
  let (ok1,lo,_) := besselIv36 1 (6*b) d
  let (ok2,_,hi) := besselIv36 2 (6*b) d
  let sc := 10^12
  let m := ceilDiv (hi*sc) lo
  let cost (p q r a : Nat) :=
    ceilDiv (p*b*a) (100*d) + ceilDiv (q*b*(4*d*m+b*sc)) (400*d*d) + ceilDiv (r*b*b*sc) (400*d*d)
  return ok1 && ok2 && 0 < lo && oscDirData.all (fun (db,ds,dd,xb,xs,xd) =>
    let direct := cost db ds dd m
    let response := (List.range 31).foldl (fun v i =>
      v + ceilDiv ((z[i]?.getD 0)*cost (xb[i]?.getD 0) (xs[i]?.getD 0) (xd[i]?.getD 0) sc) scScale) 0
    1571*100000*(direct+response) < 1000*lim*sc)
"""
for name,b,d,lim in [("ten",1,10,19848), ("fifteen",3,20,45999), ("eighteen",9,50,67871),
                     ("twenty",1,5,85526), ("last",41,200,90381)]:
    mat = [[0]*31 for _ in range(31)]
    br = [0]*31
    den = [100*(16*d*d - m*b*b) for m in rg_data["m_u_31"]]
    def kick(dist,kind):
        return (101 if dist else 100)*(4*b*d if kind=="bare" else (5 if kind=="star_same" else 1)*b*b)
    for i,j,dist,k in rg_data["trans_terms"]:
        mat[i][j] += kick(dist,k)
    for i,dist,k in rg_data["br_terms"]:
        br[i] += kick(dist,k)*10**10
    z = [0]*31
    for _ in range(100):
        zz = [(v+sum(a*n for a,n in zip(row,z))+h-1)//h for v,row,h in zip(br,mat,den)]
        if zz==z:
            break
        z=zz
    else:
        raise ValueError(name)
    scan += f"def {name} : List Nat := {z}\n"
    for i in range(0,31,4):
        scan += theorem(f"{name}Row{i}", f"(List.range {min(4,31-i)}).all (fun k => windowRow {b} {d} (k+{i}) {name}) = true")
    scan += theorem(name+"Price",f"windowScore {b} {d} {lim} {name} = true")
scan += theorem("bareMixedFree", """(cellEdges.filter inBridgeF).all (fun e =>
  (incident e).all (fun p => (p.filter inBridgeF).length < 2 || p.any starEdge ||
    p.any (fun u => !inForestF u && !inBridgeF u))) = true""")
(scratch / "RgWindows.lean").write_text(scan + "\nend CruxAttackAgy\n")
