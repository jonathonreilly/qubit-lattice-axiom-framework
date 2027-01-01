import RadiusChannelQuadratic

/-! One unit comparison far from the origin controls every earlier such comparison by midpoint positivity. No lower bound on either late reading is needed. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Channel
open Shear.Smear Shear.Probe Shear.Probe.LocalTime Filter Topology
variable (L : Mesh)

open Real
def grid (n k : ℕ) := (k+1)*base L n

def tilted (m : ℝ) (n k : ℕ) := exp (k*m) * value L n (grid L n k)

variable {n k : ℕ} (lo : 8 ≤ base L n) (m : ℝ)
include lo in
theorem grid_one (hi : base L n ≤ L.B n+1) : tilted L m n 0 ≤ 1 := by
  simpa [tilted,grid] using (in_unit L lo le_rfl hi).2

theorem grid_le {j : ℕ} (jk : j ≤ k) : grid L n j ≤ grid L n k :=
  Nat.mul_le_mul_right _ (by omega)

theorem grid_start : base L n ≤ grid L n k := by
  simpa [grid] using grid_le L (n:=n) (Nat.zero_le k)

include lo
theorem grid_nn (hi : grid L n k ≤ L.B n+1) : 0 ≤ tilted L m n k :=
  mul_nonneg (exp_pos _).le (in_unit L lo (grid_start L) hi).1

theorem grid_mid (hi : grid L n (k+2) ≤ L.B n+1) :
    tilted L m n (k+1)^2 ≤ tilted L m n k * tilted L m n (k+2) := by
  have v := mid L lo (grid_start L (k:=k)) (grid_le L (Nat.le_succ k))
    ((grid_le L (Nat.le_succ _)).trans hi)
  have e : 2*grid L n (k+1) - grid L n k = grid L n (k+2) := by
    simp only [grid,Nat.add_mul,one_mul]
    omega
  rw [e] at v
  have w : exp ((↑(k+1:ℕ):ℝ)*m)^2 = exp ((k:ℝ)*m) * exp ((↑(k+2:ℕ):ℝ)*m) := by
    rw [sq,← exp_add,← exp_add]
    push_cast
    ring_nf
  unfold tilted
  rw [mul_pow,w,mul_mul_mul_comm (exp (k*m)) (value L n _)]
  exact mul_le_mul_of_nonneg_left v (by positivity)

#print axioms grid_one
#print axioms grid_le
#print axioms grid_start
#print axioms grid_nn
#print axioms grid_mid
end Channel
end ObliqueWilson.Time.Staple.Radius
