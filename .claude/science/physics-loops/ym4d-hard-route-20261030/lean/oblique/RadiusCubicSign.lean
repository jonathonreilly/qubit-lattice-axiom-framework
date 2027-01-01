import RadiusCompensatedSign

/-! Integrate the Taylor error against the reduced density and retain a uniform negative upper bound. -/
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

def truncated (β : ℝ) (B : ℕ) (U : Field G N) :=
  reduced β B (marks N) U * (seed U * cubic β U)

include per
theorem reduced_nonneg (U : Field G N) : 0 ≤ reduced β B (marks N) U := by
  rw [ratio β per]
  exact mul_nonneg (Real.exp_pos _).le (Real.exp_pos _).le

include bp small
theorem truncate_point (U : Field G N) :
    truncated β B U ≤ compensated β B U * seed U +
      2 * 240^4 * β^4 * reduced β B (marks N) U := by
  have e : |seed U * (cubic β U - Real.exp (-β * sheet U))| ≤ 2 * (240^4 * β^4) := by
    rw [abs_mul]
    exact mul_le_mul (seed_bound U) (cubic_error β bp small U) (abs_nonneg _) (by norm_num)
  have h := mul_le_mul_of_nonneg_left (abs_le.mp e).2 (reduced_nonneg β per U)
  unfold truncated compensated
  linarith only [h]

include size
theorem truncated_total :
    (∫ U, truncated β B U ∂base G N) ≤
      (∫ U, compensated β B U * seed U ∂base G N) +
        2*240^4*β^4 * total (reduced β B (marks N)) := by
  have i {F : Fn N} (d : Continuous F) : Integrable F (base G N) :=
    d.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have c := (reduced_rp β per bp (marks N)).c
  have s := seed_cont per size
  have j : Integrable (fun U => compensated β B U * seed U) (base G N) :=
    i ((compensated_cont β per bp).mul s)
  unfold total
  rw [← integral_const_mul,← integral_add j ((i c).const_mul _)]
  exact integral_mono (i (c.mul (s.mul (cubic_cont β)))) (j.add ((i c).const_mul _))
    (truncate_point β per bp small)

theorem truncated_sign :
    (∫ U, truncated β B U ∂base G N) / Split.Z G N β ≤ -1/32768 * β^3 := by
  have zp := Information.Z_pos G ct N β
  rw [div_le_iff₀ zp]
  have h := reduced_mass β per size bp (marks N) (marks_small β bp small)
  have v := mul_le_mul_of_nonneg_left h (show 0 ≤ 2*240^4*β^4 by positivity)
  refine (truncated_total β per size bp small).trans ((add_le_add
    (compensated_sign β per size bp small) v).trans ?_)
  have e : -1/16384 + (2*240^4*3)*β ≤ -1/32768 := by linarith only [small]
  have t := mul_le_mul_of_nonneg_right e (mul_nonneg (pow_nonneg bp 3) zp.le)
  linarith only [t]


#print axioms reduced_nonneg
#print axioms truncate_point
#print axioms truncated_total
#print axioms truncated_sign
end Seam
end ObliqueWilson.Time.Staple.Radius
