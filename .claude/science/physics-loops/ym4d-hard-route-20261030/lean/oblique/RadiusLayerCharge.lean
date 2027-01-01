import RadiusPinnedCost

/-! Charge the distant support by the distance from the source minus its width. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace ReturnPath
open Local

open scoped Classical
variable (H : Region N) (D : Depth N) {p : ℝ} (hp : 1 ≤ p)
def charge (p : ℝ) (i : Site N) := if H.has i then 0 else 1 / p ^ (D.r i - 1)

include hp in
omit [NeZero N] in
theorem slope (i : Site N) (off : ¬ H.has i) :
    0 < charge H D p i ∧ ∀ j ∈ nbr i, charge H D p j ≤ p * charge H D p i := by
  have pp : 0 < p := lt_of_lt_of_le zero_lt_one hp
  rw [charge,if_neg off]
  refine ⟨by positivity,?_⟩
  intro j near
  unfold charge
  split
  · positivity
  rw [← mul_div_assoc,mul_one,div_le_div_iff₀ (by positivity) (by positivity),one_mul,
    mul_comm p,← pow_succ]
  exact pow_le_pow_right₀ hp (by have := ReturnPath.step D i j near; omega)

include hp in
theorem total_charge {B : Region N} {d : ℕ}
    (far : ∀ i, B.has i → ¬ H.has i → d ≤ D.r i)
    (b : ∀ U, |f U| ≤ 2) :
    Local.cost (charge H D p) (Staple.inside B fun _ => 2 * ‖f‖) ≤
      (N:ℝ)^4 * (4 / p^(d-1)) := by
  have pp : 0 < p := lt_of_lt_of_le zero_lt_one hp
  have h : ‖f‖ ≤ 2 := (f.norm_le (by norm_num)).mpr (by simpa only [Real.norm_eq_abs] using b)
  have e (i : Site N) : charge H D p i * Staple.inside B (fun _ => 2 * ‖f‖) i ≤
      4 / p^(d-1) := by
    unfold charge Staple.inside
    split
    · rw [zero_mul]; positivity
    next off =>
      split
      · rename_i k
        rw [div_mul_eq_mul_div,one_mul]
        exact div_le_div₀ (by norm_num) (by linarith only [h]) (by positivity)
          (pow_le_pow_right₀ hp (Nat.sub_le_sub_right (far i k off) 1))
      rw [mul_zero]; positivity
  have z := sum_le_sum (s:=univ) fun i _ => e i
  have size : Fintype.card (Site N) = N^4 := by simp [Site,Fintype.card_pi,ZMod.card]
  rw [sum_const,card_univ,nsmul_eq_mul,size,Nat.cast_pow] at z
  exact z

#print axioms slope
#print axioms total_charge
end ReturnPath
end ObliqueWilson.Time.Staple.Radius
