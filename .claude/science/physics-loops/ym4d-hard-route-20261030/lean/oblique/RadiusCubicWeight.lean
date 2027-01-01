import RadiusCutError

/-! Pointwise fourth-order comparison in units of the original fixed Wilson density. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

open Local Tube
variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)
variable (bp : 0 ≤ β) (small : β ≤ 1/100000000000000000000)

include per bp small
theorem cubic_point (U : Field G N) :
    compensated β B U * cutSeed β U ≤
      β^3 * (fixedDensity β B U * insertion U) + 20202*β^4 * fixedDensity β B U := by
  let r := Real.exp (-β * (coupling (selected B (marks N)) U + sheet U))
  have a : |r-1| ≤ 10080*β := sides_bound β bp small B U
  have b : |r| ≤ 3 := by
    rw [abs_le] at a ⊢
    constructor <;> linarith only [a,small]
  have d : |β^3 * insertion U| ≤ β^3 * 2 := by
    rw [abs_mul,abs_of_nonneg (pow_nonneg bp _)]
    exact mul_le_mul_of_nonneg_left (insertion_bound U) (pow_nonneg bp _)
  have h := prod_error (cut_error β bp (by linarith only [small]) U) a d b
  have k : cutSeed β U * r ≤ β^3 * insertion U + 20202*β^4 := by
    linarith only [(abs_le.mp h).2]
  have m : compensated β B U = r * fixedDensity β B U := by
    unfold compensated r
    rw [ratio β per,mul_add,Real.exp_add]
    ring
  rw [m]
  have w : 0 ≤ fixedDensity β B U := (Real.exp_pos _).le
  exact le_trans (le_of_eq (by ring))
    ((mul_le_mul_of_nonneg_right k w).trans_eq (by ring))

omit small in
theorem fixed_cont : Continuous (fixedDensity (N:=N) β B) := by
  rw [← restored β per (marks N)]
  exact (extend_rp β _ (selected_upper per _) (reduced_rp β per bp _) bp).c

include size in
theorem cut_Z :
    (∫ U, compensated β B U * cutSeed β U ∂base G N) ≤
      β^3 * (∫ U, fixedDensity β B U * insertion U ∂base G N) +
      20202*β^4 * total (fixedDensity (N:=N) β B) := by
  have c := fixed_cont β per bp
  have i {F : Fn N} (d : Continuous F) : Integrable F (base G N) :=
    d.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have s := seed_cont per size
  have j : Integrable (fun U => fixedDensity β B U * insertion U) (base G N) := i (c.mul insertion_cont)
  unfold total
  rw [← integral_const_mul,← integral_const_mul,
    ← integral_add (j.const_mul _) ((i c).const_mul _)]
  exact integral_mono (i ((compensated_cont β per bp).mul (cutSeed_cont β s)))
    ((j.const_mul _).add ((i c).const_mul _)) (cubic_point β per bp small)


#print axioms cubic_point
#print axioms fixed_cont
#print axioms cut_Z
end Seam
end ObliqueWilson.Time.Staple.Radius
