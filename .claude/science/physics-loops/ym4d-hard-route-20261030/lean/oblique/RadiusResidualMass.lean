import RadiusBoostBound

/-! Lower bound the residual mass directly against the usual partition function. -/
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
variable {x : Site N} {a : Fin 4} {U V : Field G N}
  (bp : 0 ≤ β) (small : β ≤ 1/64000)

include bp small
theorem marks_medium : β * ((marks N).card:ℝ) ≤ 1 := by
  have p : ((marks N).card:ℝ) ≤ 4800 := by exact_mod_cast count_marks N
  exact (mul_le_mul_of_nonneg_left p bp).trans (by linarith only [small])

theorem residual_point (B : ℕ) (U : Field G N) :
    1/2 * fixedDensity β B U ≤ density β B U := by
  let y := coupling (selected B (marks N)) U + sheet U + panel U
  have k : ((marks N).card:ℝ) ≤ 4800 := by exact_mod_cast count_marks N
  have t : y ≤ 5043 := by
    unfold y
    linarith only [(le_abs_self _).trans ((kernel_bound B (marks N) U).trans k),
      (le_abs_self _).trans (sheet_bound U),(le_abs_self _).trans (panel_bound U)]
  have h : 1/2 ≤ Real.exp (-β * y) := by
    refine le_trans ?_ (Real.add_one_le_exp _)
    linarith only [small,mul_le_mul_of_nonneg_left t bp]
  have w : density β B U = Real.exp (-β*y) * fixedDensity β B U := by
    rw [density,fixedDensity,weight,← Real.exp_add]
    unfold y residual coreAction
    apply congrArg Real.exp
    ring
  rw [w]
  exact mul_le_mul_of_nonneg_right h (Real.exp_pos _).le

include per size
theorem residual_mass :
    1/2 * Split.Z G N β ≤ total (density (N:=N) β B) := by
  rw [← full_mass β per size,total,total,← integral_const_mul]
  exact integral_mono
    (((fixed_cont β per bp).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)).const_mul _)
    ((density_cont β per bp).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    (residual_point β bp small B)

theorem medium_sign :
    (∫ U, compensated β B U * seed U ∂base G N) ≤ -1/80000 * β^3 * Split.Z G N β := by
  refine (boost_sign β per size bp small).trans ?_
  have q : -1/40000 * β^3 ≤ 0 := mul_nonpos_of_nonpos_of_nonneg (by norm_num) (pow_nonneg bp _)
  exact (mul_le_mul_of_nonpos_left (residual_mass β per size bp small) q).trans_eq (by ring)


#print axioms marks_medium
#print axioms residual_point
#print axioms residual_mass
#print axioms medium_sign
end Seam
end ObliqueWilson.Time.Staple.Radius
