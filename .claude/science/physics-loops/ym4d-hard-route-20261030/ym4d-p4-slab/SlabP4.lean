import Init

/- Finite arithmetic for row 2067. The Wilson identities, integration
   bounds and cutoff quantifiers in the note are hand arguments. -/
namespace SlabP4

theorem thinMargin :
    (1 + 7/10 + (7/10)^2/2 + (7/10)^3/6 : Rat) = 12013/6000 ∧
    (12013/6000 : Rat) > 2 ∧
    (3/4 : Rat) = 2/3 + 1/12 ∧
    (3/4 * (11/(3*9)) * (7/10) : Rat) = 77/360 ∧
    (77/360 : Rat) < 7/32 := by
  decide +kernel

theorem ordinaryDeficitComparison :
    (8/17 : Rat) < (7/10)^2 ∧
    (2 * (5/16) + 3/8 : Rat) = 1 ∧
    (5 * (2 * (5/16)^2 + (3/8)^2) + 2 * (5/16)^2 : Rat) = 15/8 ∧
    (23/47 : Rat) < (7/10)^2 ∧
    (77/270 : Rat) < 3/10 ∧
    (519/1000 : Rat)^2 < 8/17 := by
  decide +kernel

def factorial (n : Nat) : Nat :=
  match n with
  | 0 => 1
  | k + 1 => (k + 1) * factorial k

def headOrZero (coefficients : List Nat) : Nat :=
  match coefficients with
  | [] => 0
  | coefficient :: _ => coefficient

/-- Multiply by 2(1+x) in the SU(2) character basis. -/
def multiplyShifted (previous : Nat) (coefficients : List Nat) : List Nat :=
  match coefficients with
  | [] => [previous]
  | coefficient :: rest =>
    (previous + 2 * coefficient + headOrZero rest) :: multiplyShifted coefficient rest

def addCoefficients (left right : List Nat) : List Nat :=
  match left, right with
  | [], values => values
  | values, [] => values
  | x :: xs, y :: ys => (x + y) :: addCoefficients xs ys

/-- Power and Taylor sum, both cleared of denominators as in the note. -/
def scaledTaylor (strength degree : Nat) : List Nat × List Nat :=
  match degree with
  | 0 => ([1], [1])
  | k + 1 =>
    let previous := scaledTaylor strength k
    let power := (multiplyShifted 0 previous.1).map (fun (v : Nat) => strength * v)
    let carried := previous.2.map (fun (v : Nat) => 2 * (k + 1) * v)
    (power, addCoefficients carried power)

/-- Common denominator is ((d+1)!)². Return mass and twice the marked mass. -/
def contract (common index previous : Nat) (edges plates : List Nat) : Nat × Nat :=
  match edges, plates with
  | a :: moreEdges, b :: morePlates =>
    let tail := contract common (index + 1) b moreEdges morePlates
    let weight := a^3 * (common / (index + 1))^2
    (weight * b + tail.1, weight * (previous + headOrZero morePlates) + tail.2)
  | _, _ => (0, 0)

def identityPair (degree : Nat) : Nat × Nat :=
  contract (factorial (degree + 1)) 0 0 (scaledTaylor 5 degree).2 (scaledTaylor 1 degree).2

theorem lowDegree :
    (scaledTaylor 1 2).2 = [21, 8, 1] ∧ identityPair 0 = (1, 0) := by
  decide +kernel

/-- Bounds for the true mark from the positive degree-31 core and its
    Taylor remainder. Only the cleared integer comparisons are formalized. -/
set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem finiteCharacterComparison :
    let pair : Nat × Nat := identityPair 31
    let den : Nat := 2 * pair.1
    let num : Nat := pair.2
    let scale : Nat := factorial 32
    let errorNum : Nat := 2 * (3 * 10^32 + 2^32)
    0 < den ∧
    514 * den * scale + 1000 * den * errorNum < 1000 * num * scale ∧
    1000 * num * scale + 1000 * den * errorNum < 519 * den * scale := by
  decide +kernel

#print axioms thinMargin
#print axioms ordinaryDeficitComparison
#print axioms lowDegree
#print axioms finiteCharacterComparison

end SlabP4
