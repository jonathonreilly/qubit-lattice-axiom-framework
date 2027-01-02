"""Writes Walk85c.lean: self-contained (tables as literals). Lean decides; Python only proposes."""
import price_floor as pf
arr=lambda d,n: '#['+','.join(str(d.get(k,0)) for k in range(n))+']'
cnt=lambda c: '#['+','.join(f'({a},{b})' for a,b in c)+']'
grid=[l.split() for l in open('grid.txt').read().split()]
grid=[l.split() for l in open('grid.txt').read().strip().split('\n')]
chunks=[grid[i:i+7] for i in range(0,len(grid),7)]
L=[]
L.append(f'''/- Row 2184 (gap-walk85c-fable). Arithmetic only. Tables are literal copies of
   ym4d-e85/returns.tsv (row 2178) and ym4d-walk45-lean/Tables.lean counts0..3 (row 2174).
   The kernel checks closed rational/natural inequalities about the functions defined here, nothing else. -/
namespace R2184
set_option maxRecDepth 100000
set_option maxHeartbeats 0

def pathsO : Array Nat := {arr(pf.pO,57)}
def pathsM : Array Nat := {arr(pf.pM,47)}
def pathsC : Array Nat := {arr(pf.pC,47)}
def counts0 : Array (Nat × Nat) := {cnt(pf.c0)}
def counts1 : Array (Nat × Nat) := {cnt(pf.c1)}
def counts2 : Array (Nat × Nat) := {cnt(pf.c2)}
def counts3 : Array (Nat × Nat) := {cnt(pf.c3)}

def coeff (i : Nat) (c₁ c₂ : Array (Nat × Nat)) (peak : Bool) : Nat :=
  let f := fun (v : Nat × Nat) => if peak then v.2 else v.1
  4*f c₁[i-1]! + 2*f c₂[i-1]!
def ordinary (i : Nat) := coeff i counts0 counts1 false
def zeroCount (i : Nat) := coeff i counts2 counts3 false
def peakCount (i : Nat) := coeff i counts2 counts3 true

-- copied from ym4d-e85/Endpoint.lean (row 2178)
def cyclicLower (kind j : Nat) :=
  (if j % (if kind==1 then 4 else 2) == 0 then 4 else 0) +
  (if j%3 == 0 then (if kind==0 || j%6==0 then 168 else 24) else 0)
def discarded (kind i : Nat) := 4*(List.range (i-2)).foldl (fun s k =>
  let j := k+2
  s+5^(i-j-1)*cyclicLower kind j) 0
def ray (kind i : Nat) : Rat :=
  let raw := pathsO[2*i]! - discarded 0 i
  let o := if i ≤ 11 then min raw (ordinary i) else raw
  let m := min o (pathsM[2*i]! - discarded 1 i)
  (if kind == 0 then o else if kind == 1 then
    (if i ≤ 10 then min m (zeroCount i) else m)
    else min o (pathsC[2*i]! - discarded 2 i) : Nat)
def sumI (lo hi : Nat) (f : Nat → Rat) : Rat :=
  (List.range (hi-lo)).foldl (fun acc k => acc+f (lo+k)) 0
def wind (i : Nat) : Rat := if 2*i < 26 then 0 else
  240*(8:Rat)^(2*i)*(4/25:Rat)^26
def paired (kind r : Nat) := 6*(5:Rat)^r+5*wind r+
  16*sumI 2 r (fun i => (r-i:Nat)*(5:Rat)^(r-i-1)*ray kind i)
def finite (kind i : Nat) := min (ray kind i + wind i) (paired kind i)

-- the row-2178 price as a function of the fugacity x and of the middle sum T
def mon (x : Rat) (i : Nat) := x^(2*i)
def tail (x T : Rat) (kind r : Nat) := paired kind r * mon x r * T
def atDepth (x T : Rat) (kind r : Nat) :=
  2*(sumI 2 r (fun i => finite kind i * mon x i)+tail x T kind r)
def U (x T : Rat) := atDepth x T 0 29 - 48*mon x 3
def Z (x T : Rat) := atDepth x T 1 24
def C (x T : Rat) := min (U x T) (atDepth x T 2 24 - 48*mon x 3)
def H (x T : Rat) := 4*(sumI 4 11 (fun i => (peakCount i : Rat)*mon x i) +
  sumI 11 24 (fun i => paired 1 i*mon x i)+tail x T 1 24)
def J (x T : Rat) := min (U x T) (2*(sumI 2 24 (fun i =>
    min (finite 0 i - (if i==3 then 24 else 0)) (paired 2 i) * mon x i) + tail x T 2 24))
def P (x T : Rat) := Z x T + U x T*(H x T+32*mon x 3)/(1-2*U x T) +
  (4*mon x 2-32*mon x 3)*(C x T+2*U x T*J x T/(1-2*U x T))

-- row 2178 witness: reproduces its checked margin (sanity of the copy)
def trial : Rat := 199876962/1000000000
def t78 : Rat := 1-(21/1000:Rat)/(137/100+1/(1-687/1000))
def T78 : Rat := sumI 0 5 (fun i => (25*trial^2)^i) + (25*trial^2)^5/(1-25*trial^2*t78^2)
theorem copyCheck :
    P trial T78 + trial^14 + 1/10^12 < 4700771602/1000000000000 ∧
    4700771602/1000000000000 < P trial T78 + trial^14 + 2/10^12 := by decide +kernel
#print axioms copyCheck

-- room at 17/20, optimistic
def beta : Rat := 17/20
def rLo : Rat := 2040/9889
def besselUpper (b : Rat) := ([4,3,2,1] : List Rat).foldl
  (fun v j => b/(2*(j+1)+b*v)) (b/12)
def rHi : Rat := besselUpper beta
def rhoMin : Rat := (2/3)*(1+beta^2/24)
def cAt (rho x : Rat) : Rat :=
  ((x/rLo-1) + (49/10)*(4*rHi^6+rho*4*x^6) + (77/20)*(4*rHi^6+4*x^6))/(2+7*(1+rho)/10)
def cMax (x : Rat) : Rat := max (cAt rhoMin x) (cAt 1 x)

theorem roomBasics :
    beta/(4*(1+beta^2/24)) = rLo ∧ rLo < rHi ∧ rHi < 2064/10000 ∧ rhoMin < 687/1000 := by decide +kernel
#print axioms roomBasics
''')
for n,ch in enumerate(chunks):
    items=','.join(f'(({a} : Rat),({b} : Rat))' for a,b in ch)
    L.append(f'''def grid{n} : List (Rat × Rat) := [{items}]
theorem floor{n} : grid{n}.all (fun ab => decide (cMax ab.2 < P ab.1 1)) = true := by decide +kernel
#print axioms floor{n}
''')
allg='++'.join(f'grid{n}' for n in range(len(chunks)))
L.append(f'''def grid := {allg}
theorem gridChain :
    grid.length = {len(grid)} ∧ (grid.head!).1 = rLo ∧
    (List.range (grid.length-1)).all (fun i => decide ((grid[i]!).2 = (grid[i+1]!).1)) = true ∧
    grid.all (fun ab => decide (ab.1 < ab.2 ∧ 8*ab.2^2 < 1)) = true ∧
    1 ≤ 2*U (grid.getLast!).2 1 ∧ (grid.getLast!).2 = {grid[-1][1]} := by decide +kernel
#print axioms gridChain

-- the price with no tail at all (T = 0) against the same room
theorem noTail :
    cMax (2100/10000) < P (2100/10000) 0 ∧ P (21005/100000) 0 < cMax (21005/100000) ∧
    P (21243/100000) 0 < cMax (21243/100000) ∧ cMax (2125/10000) < P (2125/10000) 0 ∧
    P (2105/10000) 0 < cMax (2105/10000) ∧
    cMax (2105/10000) - P (2105/10000) 0 < 3/10000 ∧
    P (2105/10000) 1 - P (2105/10000) 0 > 4/10000 := by decide +kernel
#print axioms noTail

-- patch kernel of row 2182 (its constants A, B): subcritical window
def opposite : Rat := 617/1000
def adjacent : Rat := 964/1000
def squareMass (w : Rat) := (2*(w+w^3)*adjacent + 2*w^2*opposite + 2*w^4)/(1-w^4)
def between (w : Rat) := 1+4*w/(1-w)
theorem patchWindow :
    squareMass rLo * between rLo < 1 ∧ squareMass (21/100) * between (21/100) < 1 ∧
    squareMass (2105/10000) * between (2105/10000) < 1 ∧
    1 < squareMass (2107/10000) * between (2107/10000) := by decide +kernel
#print axioms patchWindow

-- Lemma P constants (piece sector at x = 21/100, t0 at 17/20)
def corner : Rat := 2366/10000
def pieceV : Rat := 2318/10000
def child : Rat := 1/50
def pieceFactor : Rat := 1/88
def eta : Rat := 999/1000
def t0 : Rat := 1+(17/20 : Rat)^2/24
def q : Rat := eta*pieceV/(21/100)
theorem pieceSector :
    (corner/(6/25))^13 < 5/6 ∧ pieceV/(1-child) ≤ corner ∧
    pieceFactor*(6*corner+6*corner^2) < child ∧ 0 < pieceFactor ∧ pieceFactor ≤ 1 ∧
    5*t0^2 ≤ (203*pieceFactor)^2 ∧
    (4 : Rat) ≤ q^15 ∧ (203 : Rat) ≤ q^55 ∧ (88 : Rat) ≤ q^46 ∧ 1/pieceFactor = 88 ∧
    (2 : Nat)*999^1000 ≤ 1000^1000 ∧ child/2^15 < 1/1000000 := by decide +kernel
#print axioms pieceSector
end R2184
''')
open('Walk85c.lean','w').write('\n'.join(L))
print(len(grid),'intervals',len(chunks),'chunks')
