import Init

/- Row 2026. Run with Lean 4.36.0. Each decision reduces in the kernel.
   The report supplies the geometric, analytic and transfer arguments. -/
namespace Medium
set_option maxRecDepth 16384
set_option maxHeartbeats 0

def fact : Nat → Nat
  | 0 => 1
  | n+1 => (n+1) * fact n

-- W1. Twelve positive terms of log 2 = 2 atanh(1/3).
def logNum : Nat := 69314718055
def logDen : Nat := 10^11
def logScale : Nat := fact 23 * 3^23

def logPartial : Nat :=
  (List.range 12).foldl (fun s i =>
    s + 2 * (logScale / ((2*i+1) * 3^(2*i+1)))) 0

theorem logLowerArithmetic : logPartial * logDen > logNum * logScale := by decide +kernel

theorem forgettingArithmetic :
    2^36 * logNum > 119 * 400274886 * logDen ∧
    (64 * 400274886 + 1 : Nat)^100 > 2^3457 := by decide +kernel

theorem fifthTermArithmetic :
    256 * 61 * logNum > 3 * 3608 * logDen ∧
    (2^17 * 3608 : Nat)^100 > 2^2881 := by decide +kernel

def nextPower (scale logK start : Nat) : Nat :=
  ((2^scale * (logK + start) * logNum) / (3 * logDen) - 1)^100

theorem localityFloor :
    nextPower 70 164 0 > 2^7524 ∧ nextPower 70 164 7524 > 2^8079 ∧
    nextPower 70 164 8079 > 2^8089 := by decide +kernel

theorem localityAlternativeConstants :
    nextPower 25 64 0 > 2^2888 ∧ nextPower 25 64 2888 > 2^3441 ∧
    nextPower 25 64 3441 > 2^3466 ∧ nextPower 25 64 3466 > 2^3467 := by decide +kernel

theorem publishedWindowPower : (2:Nat)^31 < 3^20 ∧ (3:Nat)^20 < 2^32 := by decide +kernel

-- W7. Integrate the degree-23 lower Taylor polynomial over 0 <= u <= 49/512.
def capScale : Nat := 128^23 * fact 23 * 512 * fact 51
def capDen (k : Nat) : Nat := 128^k * fact k * 512 * (2*k+3) * (2*k+5)
def capTerm (k : Nat) : Nat :=
  735^k * (1024*(2*k+5) - 49*(2*k+3)) * (capScale / capDen k)
def capSum (oddBit : Nat) : Nat :=
  (List.range 12).foldl (fun s i => s + capTerm (2*i + oddBit)) 0

theorem capDenominators : (List.range 24).all (fun k => capScale % capDen k == 0) = true := by
  decide +kernel

theorem capBound :
    31 * 3 * 7^3 * capSum 0 > 2000 * capScale + 31 * 3 * 7^3 * capSum 1 ∧
    (31:Nat)^14 * 10^21 < 1000^14 := by decide +kernel

-- W10. Minimal winding witness at ell = 3. Multiply through by 48*ell^2.
def countStrip (period width steps : Nat) : Nat :=
  ((List.range steps).filter (fun i => decide (i % period < width))).length

theorem windingCounterexample :
    countStrip 48 12 12 * countStrip 24 12 72 = 48 * 3^2 ∧
    (576 * 3^2 : Nat) * 11 > 2 * (12 * 72) * 24 ∧
    countStrip 24 12 72 = 72 - countStrip 24 12 72 := by decide +kernel

-- K6. One vacuum and seven charged states with r^(2w) = 1/2.
theorem chargedRatio :
    (4 + 7 : Nat) * 81 = 11 * (2 + 7)^2 ∧ (11:Nat) * 29 < 25 * 81 := by
  decide +kernel

-- K8. Triangular tail 1/(2*4^2), two such tails, and eigenvalues 3/4, 1/4.
theorem rankArithmetic :
    (2:Nat)*4^2 = 32 ∧ (32-2:Nat)*16 = 15*32 ∧
    (15:Nat)*4*4 = 3*16*5 ∧
    (9^2+1:Nat)*50 = 41*(9+1)^2 ∧ (41:Nat)*5 > 4*50 := by decide +kernel

-- L2. Encode the signs of forward bonds on a side-four three-torus.
def coord (x i : Nat) : Nat := (x / 4^i) % 4
def fwd (x i : Nat) : Nat :=
  if coord x i == 3 then x - 3*4^i else x + 4^i
def signBit (x i : Nat) : Nat :=
  (((List.range i).foldl (fun s j => s + coord x j) 0) +
    (if coord x i == 3 then 1 else 0)) % 2

def negSquare (x i j : Nat) : Bool :=
  (signBit x i + signBit (fwd x i) j + signBit x j + signBit (fwd x j) i) % 2 == 1

def negPeriod (x i : Nat) : Bool :=
  let y := fwd x i
  let z := fwd y i
  let w := fwd z i
  fwd w i == x && (signBit x i + signBit y i + signBit z i + signBit w i) % 2 == 1

theorem seamSigns :
    (List.range 64).all (fun x => (List.range 3).all (fun i =>
      negPeriod x i && (List.range 3).all (fun j => i == j || negSquare x i j))) = true := by
  decide +kernel

-- Reflection at holonomy -I on four sites, and the side-six Fourier example.
def seamBit (x : Nat) : Nat := if x == 3 then 1 else 0
def reflectBit (x : Nat) : Nat := if x == 0 then 0 else 1
def fourSinSq (k : Nat) : Nat := if k % 3 == 0 then 0 else 3
def symbolSix (x : Nat) : Nat :=
  fourSinSq (x % 6) + fourSinSq ((x / 6) % 6) + fourSinSq (x / 36)

theorem otherCycleWitnesses :
    reflectBit 0 = 0 ∧ reflectBit 2 = 1 ∧
    (List.range 4).all (fun x =>
      let y := (x + 1) % 4
      (seamBit x + reflectBit x + reflectBit y) % 2 == seamBit ((4-y) % 4)) = true ∧
    (List.range 216).all (fun x => decide (symbolSix x ≤ 9)) = true ∧
    symbolSix 43 = 9 := by decide +kernel

-- G2. Counts distinct edges picked by each vertex's highest-ranked neighbour.
def pairs : List (Nat × Nat) := [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def edges (mask : Nat) : List (Nat × Nat) :=
  ((List.range 6).filter (fun j => (mask / 2^j) % 2 == 1)).map
    (fun j => pairs.getD j (0,0))
def rankDigit (r i : Nat) : Nat := (r / 4^i) % 4
def orders : List Nat :=
  (List.range 256).filter (fun r => (List.range 4).all (fun i =>
    (List.range 4).all (fun j => i == j || rankDigit r i != rankDigit r j)))
def picks (es : List (Nat × Nat)) (r i j : Nat) : Bool :=
  es.all (fun e =>
    (e.1 != i || decide (rankDigit r e.2 ≤ rankDigit r j)) &&
    (e.2 != i || decide (rankDigit r e.1 ≤ rankDigit r j)))
def chosen (es : List (Nat × Nat)) (r : Nat) : Nat :=
  (es.filter (fun e => picks es r e.1 e.2 || picks es r e.2 e.1)).length
def graphOK (mask : Nat) : Bool :=
  let es := edges mask
  let twice := 2 * orders.foldl (fun s r => s + chosen es r) 0
  if mask == 0 || mask == 63 then twice == 24 * es.length
  else decide (24 * (es.length + 1) ≤ twice)

theorem cornerGraphs : orders.length = 24 ∧ (List.range 64).all graphOK = true := by
  decide +kernel

#print axioms logLowerArithmetic
#print axioms forgettingArithmetic
#print axioms fifthTermArithmetic
#print axioms localityFloor
#print axioms localityAlternativeConstants
#print axioms publishedWindowPower
#print axioms capDenominators
#print axioms capBound
#print axioms windingCounterexample
#print axioms chargedRatio
#print axioms rankArithmetic
#print axioms seamSigns
#print axioms otherCycleWitnesses
#print axioms cornerGraphs
end Medium
