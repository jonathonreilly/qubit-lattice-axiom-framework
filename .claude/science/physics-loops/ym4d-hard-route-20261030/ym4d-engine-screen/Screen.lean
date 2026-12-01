import Init

/- Finite algebra for row 2060. Each closed proposition reduces in the kernel.
   The infinite shell estimate and its physical interpretation are in the note. -/
namespace EngineScreen

structure Vec where
  x : Int
  y : Int
  z : Int

def opposite (a : Vec) : Vec := ⟨-a.x, -a.y, -a.z⟩

def cross (a b : Vec) : Vec :=
  ⟨a.y*b.z - a.z*b.y, a.z*b.x - a.x*b.z, a.x*b.y - a.y*b.x⟩

def dot (a b : Vec) : Int := a.x*b.x + a.y*b.y + a.z*b.z

def basis : List Vec := [⟨1,0,0⟩, ⟨0,1,0⟩, ⟨0,0,1⟩]

structure Letter where
  mark : Nat
  value : Vec

def insertIf (on : Bool) (mark : Nat) (v : Vec) : List Letter :=
  if on then [⟨mark, v⟩] else []

/-- Minus the real part of three pure quaternion insertions, in word order. -/
def finishTriple (a b : Letter) (rest : List Letter) : Int :=
  (rest.map fun c =>
    if a.mark != b.mark && a.mark != c.mark && b.mark != c.mark then
      dot (cross a.value b.value) c.value
    else 0).sum

def afterFirst (a : Letter) : List Letter → Int
  | [] => 0
  | b :: rest => finishTriple a b rest + afterFirst a rest

def allTriples : List Letter → Int
  | [] => 0
  | a :: rest => afterFirst a rest + allTriples rest

/-- V_x U⁺ V_{x+s}⁻¹ (U⁻)⁻¹. The two background halves each carry H.
    The three marks select one angle, one temporal and one spatial field. -/
def faceWord (h z u : Vec) (bTop uTop zLeft : Bool) : List Letter :=
  let upper := insertIf bTop 1 h
  let lower := insertIf (!bTop) 1 (opposite h)
  insertIf zLeft 2 z ++ upper ++ insertIf uTop 3 u ++ upper ++
    insertIf (!zLeft) 2 (opposite z) ++ lower ++
    insertIf (!uTop) 3 (opposite u) ++ lower

def faceMatch (h z u : Vec) (bTop uTop zLeft : Bool) : Bool :=
  let bracket := 2 * dot z (cross h u)
  let expected := if uTop == bTop then 0 else if uTop then bracket else -bracket
  allTriples (faceWord h z u bTop uTop zLeft) == expected

def bits : List Bool := [false, true]

theorem faceCoefficient :
    (basis.all fun h => basis.all fun z => basis.all fun u =>
      bits.all fun bTop => bits.all fun uTop => bits.all fun zLeft =>
        faceMatch h z u bTop uTop zLeft) = true := by decide +kernel

theorem quaternionCharge :
    ((basis.map fun v =>
       let w := cross ⟨1,0,0⟩ v
       4 * dot w w).sum : Int) = 8 := by decide +kernel

abbrev Matrix := Nat → Nat → Int

def productEntry (size : Nat) (a b : Matrix) (i j : Nat) : Int :=
  ((List.range size).map fun k => a i k * b k j).sum

def traceOf (size : Nat) (a : Matrix) : Int :=
  ((List.range size).map fun i => a i i).sum

def scaledIdentity (size : Nat) (a : Matrix) (scale : Int) : Bool :=
  (List.range size).all fun i => (List.range size).all fun j =>
    a i j == (if i == j then scale else 0)

/-- The 9-node time interval, Neumann ends, spatial eigenvalue 2. -/
def slabK (i j : Nat) : Int :=
  if i == j then (if i == 0 || i == 8 then 2 else 4)
  else if i + 1 == j || j + 1 == i then -1 else 0

def minor9 : Nat → Int
  | 0 => 1
  | 1 => 2
  | n + 2 => (if n + 2 == 9 then 2 else 4) * minor9 (n + 1) - minor9 n

def slabAdj (i j : Nat) : Int := minor9 (min i j) * minor9 (8 - max i j)

theorem slabInverse :
    0 < minor9 9 ∧ scaledIdentity 9 (productEntry 9 slabK slabAdj) (minor9 9) = true := by
  decide +kernel

def middle : List Nat := [2,3,4,5]

/-- Multiply Var(Y₀) by 8 det(K). Take unit colour factor and D=1. -/
def slabVarNumerator : Int :=
  (middle.map fun t =>
    slabAdj t t + 2 * slabAdj t (t+1) + slabAdj (t+1) (t+1)).sum

/-- Multiply Cov(X,Y₀) by 4 det(K), using the upper and lower endpoint legs. -/
def slabCovNumerator (r : Int) : Int :=
  (middle.map fun (t : Nat) =>
    let b0 := Int.ofNat t - 4*r
    let b1 := b0 + 1
    (r*b1 - b0) * (slabAdj (t+1) (t+1) + slabAdj (t+1) t) +
      (b1 - r*b0) * (slabAdj t t + slabAdj t (t+1))).sum

theorem slabContractions :
    slabVarNumerator * 21728 = 7967 * (8 * minor9 9) ∧
    slabCovNumerator 0 * 2716 = 993 * (4 * minor9 9) ∧
    slabCovNumerator 1 * 10864 = 7967 * (4 * minor9 9) ∧
    (993 / 2716 : Rat) - 7967 / 21728 = -23 / 21728 := by decide +kernel

/-- Four interior sites in a square of side three, in time-major order. -/
def sameRowOrColumn (i j : Nat) : Bool := i/2 == j/2 || i%2 == j%2

def sheetK (i j : Nat) : Int :=
  if i == j then 4 else if sameRowOrColumn i j then -1 else 0

def sheetG24 (i j : Nat) : Int :=
  if i == j then 7 else if sameRowOrColumn i j then 2 else 1

def timeSkew (i j : Nat) : Int :=
  if i + 2 == j then 1 else if j + 2 == i then -1 else 0

def sheetGW : Matrix := productEntry 4 sheetG24 timeSkew

theorem sheetContractions :
    scaledIdentity 4 (productEntry 4 sheetK sheetG24) 24 = true ∧
    traceOf 4 (productEntry 4 sheetGW sheetGW) = -192 ∧
    (192 / (9 * 24^2) : Rat) = 1/27 ∧
    ((2 / 9 : Rat) * (2 + 2) / 24) = 1/27 := by decide +kernel

/-- Coefficients in units c_H/(24π²). The three factors are the time
    fraction, equal-time propagator factor and transverse fraction. -/
def projectedRate (timeFraction alpha : Rat) : Rat :=
  12 * timeFraction * (1/2) * (2/3) * alpha^2

theorem screenRates :
    projectedRate (1/2) 1 / 11 = 2/11 ∧ projectedRate (1/2) 2 / 11 = 8/11 ∧
    (2/11 : Rat) < 1/2 ∧ (1/2 : Rat) < 2/3 ∧ (2/3 : Rat) < 8/11 ∧
    (8/11 : Rat) - 2/3 = 2/33 ∧ (8/11 : Rat) - 1/2 = 5/22 ∧
    projectedRate (3/4) 2 / 11 = 12/11 ∧
    (8/12 : Rat) = 2/3 ∧ (8/3 : Rat) = 4*(8/12) ∧ (8/(4*2) : Rat) = 1 := by
  decide +kernel

#print axioms faceCoefficient
#print axioms quaternionCharge
#print axioms slabInverse
#print axioms slabContractions
#print axioms sheetContractions
#print axioms screenRates

end EngineScreen
