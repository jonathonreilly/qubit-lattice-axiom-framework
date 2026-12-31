import WilsonPlaneTrade

/-!
Volume bound for the SU(2) insertion. The right side depends only
on β. Scaling the signal by w² costs the eighth power of w here.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Temporal
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] (L : Slab N) (x : Site N) {i : Fin 4} (hi : i < 2)
  (r : SU) (l : L.a = 5) (h : (x 2).val = 5)

def allowance (β : ℝ) := 64^2 * 12800 * β * (TraceApprox.price β)^4 * (cap β)^6

variable (β : ℝ) (op : L.opposed) (bp : 0 < β)
  {q : ℕ} (hq : 2 ≤ q) (per : N = 8*q)
include l h op bp hq per

theorem rate :
    (q:ℝ) * (loss L x hi β)^4 ≤ allowance β := by
  let z := 12800 * β * cap β ^ 2
  let D := Real.sqrt (z / q)
  have p : 0 < (q:ℝ) := by positivity
  have e : q * D^2 = z := by
    have k : 0 ≤ z := by unfold z; positivity
    unfold D
    rw [Real.sq_sqrt (by positivity),mul_div_cancel₀ _ p.ne']
  have a (u : SU) : errorAt ct β (leg i u) N 2 ≤ D := by
    have j := local_bound ct β (su_bound 2 (by decide)) (leg i u) (su_symm 2 (by decide))
      (su_cyclic 2 (by decide)) bp (t:=2) (q:=q) (N:=N) (by decide)
      (by omega) (by omega) (by omega)
    exact le_of_sq_le_sq (le_of_mul_le_mul_left (j.trans e.ge) p) (Real.sqrt_nonneg _)
  have b := trade L x hi l h β op bp (Real.sqrt_nonneg _) a
  have u := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (sq_nonneg _) b 2) p.le
  calc
    _ = (q:ℝ) * ((loss L x hi β)^2)^2 := by ring
    _ ≤ _ := u
    _ = (64 * ((TraceApprox.price β)^2 * (cap β)^2))^2 * (q * D^2) := by unfold D; ring
    _ = _ := by rw [e]; unfold z allowance; ring

theorem sufficient (w : ℝ) {ε : ℝ} (ep : 0 < ε)
    (volume : w^8 * allowance β < q * ε^4) :
    w^2 * loss L x hi β < ε := by
  have b := mul_le_mul_of_nonneg_left (rate L x hi l h β op bp hq per)
    (show 0 ≤ w^8 by positivity)
  by_contra! d
  have a := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ ep.le d 4) (Nat.cast_nonneg (α:=ℝ) q)
  linarith only [a,b,volume]

#print axioms rate
#print axioms sufficient
end ObliqueWilson.Time.Temporal
