import Init

set_option autoImplicit false
set_option maxRecDepth 8000
set_option maxHeartbeats 4000000

namespace CellsRepair

-- The kernel decisions below concern finite arithmetic, a finite class
-- recurrence and local lattice counts. The integrals, graph interpretation,
-- Bessel remainder estimate and implications for the seed are written proofs.

def fact (n : Nat) : Nat :=
  match n with
  | 0 => 1
  | k + 1 => (k + 1) * fact k

def pairCount (d : Nat) : Nat :=
  match d with
  | 0 => 1
  | k + 1 => (2 * k + 1) * pairCount k

def radial (d : Nat) : Nat := 2^d * fact (d + 1)

-- The aligned second, fourth and tenth moment ratios and one mixed fourth moment.
theorem moments :
    pairCount 1 * 4 = radial 1 ∧ pairCount 2 * 8 = radial 2 ∧
    pairCount 5 * 512 = 21 * radial 5 ∧ radial 2 = 24 ∧
    2^5 * 21 > (512 : Nat) := by decide +kernel

-- E[(3+24t²+8t⁴)²]/640² is the degree-four lobe integral.
-- The first equality includes the other lobe, whose integral is 1/64.
-- The remaining equalities check the full character and the theta factors.
theorem graphArithmetic :
    (128 * 9 + 144 * 32 + 624 * 16 + 384 * 10 + 64 * 7) * 52428800 =
      313 * (128 * 640^2 * 64 : Nat) ∧
    2^2 * 5^2 = (100 : Nat) ∧
    (16 : Nat) - 2 * 4 = 8 ∧
    2^4 * 3^3 = (12 * 36 : Nat) ∧ 12 * (16 + 2 * 4) = (8 * 36 : Nat) := by decide +kernel

-- Common denominator q^20 * 6! * 14! for terms at h=p/q, up to k=6 and n=8.
def bTerm (n k p q : Nat) : Nat :=
  p^(n + 2*k) * q^(20 - (n + 2*k)) * (fact 6 / fact k) * (fact 14 / fact (n+k))

def bLo (n p q : Nat) : Nat :=
  (List.range 6).foldl (fun (acc : Nat) (k : Nat) => acc + bTerm n k p q) 0

def bHi (n p q : Nat) : Nat := bLo n p q + 2 * bTerm n 6 p q

-- Outward brackets from six positive terms and twice the first omitted term.
-- These check finite rational endpoints after clearing denominators.
theorem squareHalf :
    937109945264 * (bHi 1 1 4)^4 < 10^15 * 4 * (bLo 2 1 4)^4 ∧
    10^15 * 4 * (bHi 2 1 4)^4 < 937109945265 * (bLo 1 1 4)^4 := by
  decide +kernel

def thetaLoNum : Nat := 12 * (bLo 2 123 500)^4 * (bLo 3 123 500)^3
def thetaHiNum : Nat := 12 * (bHi 2 123 500)^4 * (bHi 3 123 500)^3
def thetaLoDen : Nat := (bHi 1 123 500)^7
def thetaHiDen : Nat := (bLo 1 123 500)^7

theorem thetaAtEndpoint :
    2588616636 * thetaLoDen < 10^18 * thetaLoNum ∧
    10^18 * thetaHiNum < 2588616637 * thetaHiDen ∧
    372760795 * thetaLoDen < 10^15 * 144 * thetaLoNum ∧
    10^15 * 144 * thetaHiNum < 372760796 * thetaHiDen := by decide +kernel

abbrev Degree := Nat × Nat
abbrev Support := List Degree

def includeDegree (s : Support) (d : Degree) : Support :=
  if s.contains d then s else d :: s

def unionS (s t : Support) : Support := t.foldl includeDegree s

def timesS (s t : Support) : Support :=
  s.foldl (fun (seen : Support) (a : Degree) =>
    t.foldl (fun (acc : Support) (b : Degree) =>
      let c : Degree := (a.1 + b.1, a.2 + b.2)
      if c.1 ≤ 4 ∧ c.2 ≤ 3 then includeDegree acc c else acc) seen) []

-- Positive series truncated modulo X^5 and Y^4. Seven factors of
-- positive total degree suffice in this box.
def seriesS (s : Support) : Support :=
  (List.range 7).foldl (fun (z : Support) (_i : Nat) => unionS z (timesS z s)) [(0, 0)]

def childStep (old : Support) : Support :=
  let sq : Support := [(4, 0)]
  let evenEdge : Support := [(0, 1)]
  let bridge : Support := timesS evenEdge (seriesS evenEdge)
  let child : Support := timesS (unionS [(0, 0)] bridge) old
  let tour : Support := timesS sq (seriesS child)
  let extra : Support := timesS tour child
  let multiple : Support := timesS (timesS tour tour) (seriesS tour)
  unionS sq (unionS extra multiple)

-- In the bidegree box the bare square is the entire fixed support.
theorem countedFour :
    childStep [] = [(4, 0)] ∧ childStep [(4, 0)] = [(4, 0)] ∧
    (childStep [(4, 0)]).contains (4, 3) = false ∧
    (12 * 4 * 3 : Nat) = 144 := by decide +kernel

-- Base-five coordinates for the three lattice directions. Adding 100 to a
-- coordinate difference makes all natural-number subtractions exact.
abbrev Shape := List Nat

def sq (e f : Nat) : Shape := [0, e, f, e + f]
def rect (e f : Nat) : Shape := [0, e, 2*e, f, e+f, 2*e+f]
def cube : Shape := [0, 1, 5, 6, 25, 26, 30, 31]
def cubeHex (a b : Nat) : Shape := cube.filter (fun (v : Nat) => v != a && v != b)
def squares : List Shape := [sq 1 5, sq 1 25, sq 5 25]
def hexes : List Shape :=
  let flat : List Shape := [rect 1 5, rect 5 1, rect 1 25, rect 25 1, rect 5 25, rect 25 5]
  let ev : List Nat := [0, 6, 26, 30]
  let od : List Nat := [1, 5, 25, 31]
  flat ++ ev.flatMap (fun (a : Nat) => od.map (fun (b : Nat) => cubeHex a b))

def offsets (s t : Shape) : List Nat :=
  s.foldl (fun (seen : List Nat) (x : Nat) =>
    t.foldl (fun (acc : List Nat) (y : Nat) =>
      let k : Nat := 100 + x - y
      if acc.contains k then acc else k :: acc) seen) []

def meeting (s : Shape) (family : List Shape) : Nat :=
  family.foldl (fun (n : Nat) (t : Shape) => n + (offsets s t).length) 0

def incidences (s : Shape) : Nat × Nat := (meeting s squares, meeting s hexes)

-- Incompatibilities of a square and each of the three hexagon shapes.
theorem cycleCounts :
    squares.length * 4 = 12 ∧ hexes.length * 6 = 132 ∧
    incidences (sq 1 5) = (33, 340) ∧ incidences (rect 1 5) = (46, 466) ∧
    incidences (cubeHex 0 1) = (46, 461) ∧ incidences (cubeHex 0 31) = (48, 478) := by
  decide +kernel

-- Two slabs, with identical pairs carrying one half. The last inequality
-- allows the distance dressing on all eight occurrences in the printed bound.
theorem doubleRoot :
    2 * (4 * (33 - 1) - 6 + 2) = (248 : Nat) ∧ 17 * 8^2 = (34 * 32 : Nat) ∧
    34 * 5001^8 < (35 * 5000^8 : Nat) := by decide +kernel

def choose (n k : Nat) : Nat :=
  if k ≤ n then fact n / (fact k * fact (n-k)) else 0

-- Uniform per-bond caps obtained by bounding the entire graph moment by one.
-- These are not a product of independent endpoint contraction factors.
def bondCap (j minDeg : Nat) : Nat :=
  (List.range (j+1)).foldl (fun (acc : Nat) (k : Nat) =>
    if 2*k ≤ j ∧ minDeg ≤ j-2*k then
      acc + (j+1) * 2^(j-2*k) * choose (j-k) k
    else acc) 0

theorem bondCaps :
    ([1,2,3,4,5,6,7,8] : List Nat).map (fun (j : Nat) => bondCap j 0) =
      [4,15,48,145,420,1183,3264,8865] ∧
    ([2,4,6,8] : List Nat).map (fun (j : Nat) => bondCap j 2) = [12,140,1176,8856] ∧
    ([3,5,7] : List Nat).map (fun (j : Nat) => bondCap j 3) = [32,384,3200] := by
  decide +kernel

-- One-dimensional closed walks of length 2i on a ten-cycle, i ≤ 10.
def closed1 (i : Nat) : Nat :=
  choose (2*i) i + 2 * choose (2*i) (i+5) + 2 * choose (2*i) (i+10)

def closed3 (m : Nat) : Nat :=
  (List.range (m+1)).foldl (fun (s : Nat) (a : Nat) =>
    (List.range (m-a+1)).foldl (fun (t : Nat) (b : Nat) =>
      t + choose (2*m) (2*a) * choose (2*(m-a)) (2*b) *
        closed1 a * closed1 b * closed1 (m-a-b)) s) 0

-- An ordinary odd walk to one specified neighbour, by symmetry on its last step.
def toNeighbour (n : Nat) : Nat := closed3 ((n+1)/2) / 6

def polynomialAt (n : Nat) : Int :=
  (List.range (n/2+1)).foldl (fun (s : Int) (k : Nat) =>
    s + (-5 : Int)^k * (choose (n-k) k : Int) * (toNeighbour (n-2*k) : Int)) 0

-- P_19(A) = U_19(A) - U_17(A) for the six-regular non-backtracking count.
theorem nineteenSteps :
    polynomialAt 19 - polynomialAt 17 = (91111518401 : Int) ∧
    91111148888 + 1 + 4 * choose 19 9 = (91111518401 : Nat) := by decide +kernel

-- Bounds on the padded odd ratio at 1/2 and the trail lower bound at 10^-13.
-- The small-coupling comparison for the ratio itself uses r1Lo ≤ beta/4.
theorem paddedPrices :
    10^9 * bHi 8 1 4 < 2 * bLo 1 1 4 ∧
    (2^43+1)*1000 < (1001*(2^43-1) : Nat) ∧
    1001 * (2*1001 + 1000) < (4 * 1000^2 : Nat) ∧
    10^6 * 10 * 4 < (10^9 : Nat) ∧
    9 * 64^12 > (625 * 10^17 : Nat) := by decide +kernel

def seedNum : Nat := 5000 * 21504 * 123 * 5001^2 * 1200000^4
def seedDen : Nat := 3 * 250 * 5000^2 * 2^120

-- Exact bounds on the margin 1-q needed by the printed seed arithmetic.
-- Also checks the two-period multiplier, the threshold and the mass constant.
theorem seedArithmetic :
    27518978 * seedDen < 10^12 * seedNum ∧
    10^12 * seedNum < 27518979 * seedDen ∧
    2 * 192 * 8 = (3072 : Nat) ∧ 14 * 192 * 8 = (21504 : Nat) ∧
    3 * 1650 < (4997 : Nat) ∧
    3 * 20000000 = (50 * 1200000 : Nat) := by decide +kernel

end CellsRepair

#print axioms CellsRepair.moments
#print axioms CellsRepair.graphArithmetic
#print axioms CellsRepair.squareHalf
#print axioms CellsRepair.thetaAtEndpoint
#print axioms CellsRepair.countedFour
#print axioms CellsRepair.cycleCounts
#print axioms CellsRepair.doubleRoot
#print axioms CellsRepair.bondCaps
#print axioms CellsRepair.nineteenSteps
#print axioms CellsRepair.paddedPrices
#print axioms CellsRepair.seedArithmetic
