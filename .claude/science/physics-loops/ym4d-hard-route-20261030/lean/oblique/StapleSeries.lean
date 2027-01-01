import StapleAdvance

/-! Accumulate the near contraction and the cost of the other
route around a finite periodic lattice. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}
namespace Strip
variable {s j : ℕ} {H : Finset ℕ} {q : ℝ}

theorem series {B t : ℕ} (per : N = 2*B) (h : f ∈ oddSlab)
    (w : Window β N s q) (p : 0 ≤ q) (u : q ≤ 1) (hp : 0 < s)
    (m k : ℕ) (lo : 4 ≤ t) (hi : 2*(t+k*s) ≤ B)
    (room : t+k*s+m*s+3 ≤ B) :
    V β f (2*(t+k*s)) ≤ q^k * V β f (2*t) + k * (double q ^ m * Q β f) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Nat.succ_mul k s,← add_assoc] at hi room ⊢
    have a := advance β per h w p u hp m (t:=t+k*s) (by omega) hi room
    have z := mul_le_mul_of_nonneg_left (ih (by omega) (by omega)) p
    have d : 0 ≤ double q := add_nonneg p (mul_nonneg (sub_nonneg.mpr u) p)
    have r := mul_le_mul_of_nonneg_right u (show 0 ≤ (k:ℝ) * (double q ^ m * Q β f) from
      mul_nonneg (Nat.cast_nonneg _) (mul_nonneg (pow_nonneg d _) (Columns.nonneg _ _)))
    rw [pow_succ,Nat.cast_succ]
    linarith only [a,z,r]

theorem ratio {B : ℕ} (per : N = 2*B)
    (w : Window β N s q) (p : 0 ≤ q) (u : q ≤ 1)
    (m k : ℕ) (lo : 4 ≤ s) (hi : 2*((k+1)*s)+6 ≤ B)
    (room : 2*(m*s) ≤ B) :
    V β (clover N) (2*((k+1)*s)) ≤ q^k * V β (clover N) (2*s) + 4*k*(double q^m) := by
  rw [Nat.succ_mul k s,add_comm (k*s)] at hi ⊢
  have a := series β per odd w p u (by omega) m k lo (by omega) (by omega)
  have d : 0 ≤ double q := add_nonneg p (mul_nonneg (sub_nonneg.mpr u) p)
  linarith only [a,mul_le_mul_of_nonneg_left (Shear.moment β N)
    (show 0 ≤ (k:ℝ)*double q^m by positivity)]

#print axioms series
#print axioms ratio
end Strip
end ObliqueWilson.Time.Staple
