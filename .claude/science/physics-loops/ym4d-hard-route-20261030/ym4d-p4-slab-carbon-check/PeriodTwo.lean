import Init

set_option autoImplicit false

namespace PeriodTwo

structure Quaternion where
  r : Int
  i : Int
  j : Int
  k : Int

def mul (x y : Quaternion) : Quaternion :=
  ⟨x.r*y.r - x.i*y.i - x.j*y.j - x.k*y.k,
   x.r*y.i + x.i*y.r + x.j*y.k - x.k*y.j,
   x.r*y.j - x.i*y.k + x.j*y.r + x.k*y.i,
   x.r*y.k + x.i*y.j - x.j*y.i + x.k*y.r⟩

def star (x : Quaternion) : Quaternion := ⟨x.r, -x.i, -x.j, -x.k⟩
def axis : Quaternion := ⟨0, 1, 0, 0⟩
def basis : List Quaternion := [⟨1, 0, 0, 0⟩, axis, ⟨0, 0, 1, 0⟩, ⟨0, 0, 0, 1⟩]

def firstUpper (x y : Quaternion) : Int := (mul (mul x axis) (star y)).r
def firstLower (x y : Quaternion) : Int := (mul (mul x (star y)) axis).r

/-- Coefficients of both derivatives on the real quaternion basis. -/
def coefficientCheck (x y : Quaternion) : Bool :=
  let parallel := x.r*y.r + x.i*y.i
  let perpendicular := x.j*y.j + x.k*y.k
  decide (firstUpper x y + firstUpper y x = 0 ∧
    firstLower x y + firstLower y x = 0 ∧
    (mul x (star y)).r = parallel + perpendicular ∧
    (mul (mul (mul x axis) (star y)) axis).r = perpendicular - parallel)

theorem periodTwoCoefficients :
    (basis.all fun x => basis.all fun y => coefficientCheck x y) = true := by
  decide +kernel

/-- All curvatures here are divided by beta. The integral bounds are hand proofs. -/
theorem finiteWitness :
    (1/12 : Rat) / (16*3) = 1/576 ∧
    (128^2 - 1 : Rat) / 3456 > 4 ∧
    (1 : Rat) - 2 / (2 * 128^2) > 1/2 ∧
    (1 : Rat) + (128^2 - 1) / (4 * 128^2) < 5/4 ∧
    (1 : Rat) + (5 * 128^2 + 7) / (6 * 128^2) < 2 ∧
    (1 : Rat) + (4 * 128^2) / (2 * 128^2) = 3 := by
  decide +kernel

end PeriodTwo

#print axioms PeriodTwo.periodTwoCoefficients
#print axioms PeriodTwo.finiteWitness
