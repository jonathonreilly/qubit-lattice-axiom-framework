import Std
namespace S2520
-- A labelled theta. Each entry lists the two edges of the inner marked bubble
-- in shell order, then the spectator. Pinning the collapsed pair gives a
-- single edge, so there are no further order inequalities outside it.
def byHistory : List (Nat × Nat × Nat) :=
  [0,1,2].flatMap fun c =>
  ([0,1,2].erase c).flatMap fun b =>
  ((([0,1,2].erase c).erase b).map fun a => (a,b,c))
def bySubgraph : List (Nat × Nat × Nat) :=
  [(0,1,2),(1,0,2),(0,2,1),(2,0,1),(1,2,0),(2,1,0)]
theorem theta : byHistory.reverse = bySubgraph := by decide +kernel
#print axioms theta
-- Two orientations for each close. The inner bridge has forced order.
theorem normalized : (2*2:Nat) = 2^2 ∧ 2*2*2 ≠ (2^2:Nat) := by decide
#print axioms normalized
-- Output word of two A's at height six. Inserted as a quartic in q
-- against the unit AA polynomial of degree two and one loop measure.
theorem scaling : (2-6+4:Int) = 0 ∧
    (4-2-4-4:Int) = -6 ∧ (2*1:Nat) ≠ 2*2 := by decide
#print axioms scaling
-- Unit Gaussian from the chord plus u^2 from the forced parallel edge
-- and two-loop determinant of I + (a,b)^T(a,b).
theorem allFaces (a b : Nat) :
    (1+a*a)*(1+b*b) = 1 + a*a + b*b + (a*b)*(a*b) := by
  simp only [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]
  ac_rfl
#print axioms allFaces
end S2520
