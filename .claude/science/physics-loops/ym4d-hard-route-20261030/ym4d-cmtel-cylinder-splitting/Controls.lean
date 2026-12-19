import Init

namespace Row2309

-- With x = 1/4 the time fold is (4+1)^2/(4^2+1).
theorem separatedFold :
    (4 + 1 : Nat)^2 = 25 ∧ 4^2 + 1 = (17 : Nat) ∧
    2 * (4 + 1)^2 < (3 : Nat) * (4^2 + 1) := by decide
#print axioms separatedFold

-- 1/2 exceeds the ordinary-aspect allowance 1/6000.
theorem ordinaryThreshold : 2 < (6000 : Nat) := by decide
#print axioms ordinaryThreshold

-- At x = 1 the limiting two-state fold exceeds 3/2.
theorem collapsingFold :
    2 * (1 + 1 : Nat)^2 > 3 * (1^2 + 1) := by decide
#print axioms collapsingFold

-- A link in four dimensions has two plaquettes per transverse direction.
theorem incidentPlaquettes : 2 * (4 - 1) = (6 : Nat) := by decide
#print axioms incidentPlaquettes

-- Test the two bounds on the missed fine-pin variance for n = 3.
-- H/12 is the half-interval, and E/2 averages states 0 and 1 together.
private inductive Slot where
  | first | second | third

private abbrev Matrix3 := Slot → Slot → Nat

private def rows (r0 r1 r2 : Nat × Nat × Nat) : Matrix3 := fun i j =>
  let row := match i with
    | .first => r0
    | .second => r1
    | .third => r2
  match j with
  | .first => row.1
  | .second => row.2.1
  | .third => row.2.2

private def mul3 (a b : Matrix3) : Matrix3 := fun i j =>
  a i .first * b .first j + a i .second * b .second j + a i .third * b .third j

private def trace3 (a : Matrix3) := a .first .first + a .second .second + a .third .third

private def half := rows (8, 3, 1) (3, 7, 2) (1, 2, 9)
private def partition := rows (1, 1, 0) (1, 1, 0) (0, 0, 2)

-- Both integer matrices now share the denominator 2 * 12^2.
private def exactStep : Matrix3 := fun i j => 2 * mul3 half half i j
private def observedStep := mul3 (mul3 half partition) half
private def cubeTrace (a : Matrix3) := trace3 (mul3 (mul3 a a) a)
private def mixedTrace := trace3 (mul3 observedStep (mul3 exactStep exactStep))

theorem noncommutingSew :
    mul3 exactStep observedStep .first .second ≠ mul3 observedStep exactStep .first .second ∧
    cubeTrace observedStep < mixedTrace ∧
    3 * mixedTrace < 2 * cubeTrace exactStep + cubeTrace observedStep := by decide
#print axioms noncommutingSew

end Row2309
