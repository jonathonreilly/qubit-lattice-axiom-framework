import StapleRight

/-! A return bound with nonuniform factors and a single
uniform factor in the forward direction. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
namespace Triple
open Strip
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

variable {B t s m : ℕ} {r : ℕ → ℝ} {q : ℝ}
variable (per : N = 2*B) (front : Across β N B s q) (p : 0 ≤ q) (u : q ≤ 1)
  (back : Along β N B s m r) (z : ∀ i, 0 ≤ r i) (room : 2*(m*s) ≤ B)
include per front p u back z room

theorem series (h : f ∈ oddSlab) (k : ℕ) (lo : 4 ≤ t) (hi : 2*(t+k*s)+6 ≤ B) :
    V β f (2*(t+k*s)) ≤ q^k * V β f (2*t) + k * ((∏ i ∈ range m, r i) * Q β f) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Nat.succ_mul k s,← add_assoc] at hi ⊢
    have a := step_bound β per h back z room front (t:=t+k*s) (by omega) hi
    have c := mul_le_mul_of_nonneg_left (ih (by omega)) p
    have b := mul_le_mul_of_nonneg_right u
      (mul_nonneg (Nat.cast_nonneg k) (mul_nonneg
        (prod_nonneg (s:=range m) fun i _ => z i) (Columns.nonneg β f)))
    rw [pow_succ,Nat.cast_succ]
    linarith only [a,c,b]

theorem ratio (k : ℕ) (lo : 4 ≤ s) (hi : 2*((k+1)*s)+6 ≤ B) :
    V β (clover N) (2*((k+1)*s)) ≤
      q^k * V β (clover N) (2*s) + 4*k*(∏ i ∈ range m, r i) := by
  rw [Nat.succ_mul k s,add_comm (k*s)] at hi ⊢
  have a := Triple.series β per front p u back z room odd k lo hi
  linarith only [a,mul_le_mul_of_nonneg_left (Shear.moment β N)
    (mul_nonneg (Nat.cast_nonneg k) (prod_nonneg (s:=range m) fun i _ => z i))]

#print axioms series
#print axioms ratio

end Triple
end ObliqueWilson.Time.Staple
