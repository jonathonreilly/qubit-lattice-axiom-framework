import Std

namespace Swaps
-- In units 1,i,j,k, with the middle factor inverted by conjugation.
structure Q where
  a : Int
  b : Int
  c : Int
  d : Int
  deriving DecidableEq
def mul (x y : Q) : Q :=
  ⟨x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d, x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,
   x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b, x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a⟩
def bar (x : Q) : Q := ⟨x.a,-x.b,-x.c,-x.d⟩
def swap (x y z : Q) := mul (mul x (bar y)) z
def o : Q := ⟨1,0,0,0⟩
def i : Q := ⟨0,1,0,0⟩
def j : Q := ⟨0,0,1,0⟩
def k : Q := ⟨0,0,0,1⟩
def neg (x : Q) : Q := ⟨-x.a,-x.b,-x.c,-x.d⟩
theorem identityInput : swap o o o = o ∧ swap o (swap o o o) o = o := by decide
#print axioms identityInput

theorem different :
    swap i o j = k ∧ swap j o i = neg k ∧
    swap i (swap i o j) j = neg o ∧ swap j (swap j o i) i = neg o ∧
    k ≠ i ∧ k ≠ o ∧ k ≠ j ∧ neg k ≠ i ∧ neg k ≠ o ∧ neg k ≠ j ∧
    neg o ≠ i ∧ neg o ≠ o ∧ neg o ≠ j := by decide
#print axioms different

-- The two branches in the convolution bound and the mismatch estimate.
theorem bounds : 4^2 ≤ 2*3^2 ∧ 4*4*2*4 ≤ 128 := by decide
#print axioms bounds

-- Exact scalar trace-budget comparisons for separating the one-box tests.
theorem witness : 6*23 < 7*20 ∧ 23^2 ≤ 2*20^2 ∧ 21*23 < 3*200 ∧ 23 < 3*100 := by decide
#print axioms witness
end Swaps
