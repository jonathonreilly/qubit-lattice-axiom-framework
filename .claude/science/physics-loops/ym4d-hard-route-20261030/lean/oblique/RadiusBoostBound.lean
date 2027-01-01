import RadiusFineLoss

/-! Put the three exponentials back into the integrand with their signs reversed. The error is then measured against the residual density. -/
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

theorem loss_gain (x : ℝ) : loss β x = Real.exp (-β*x) * gain β x := by
  rw [loss,gain,mul_sub,← Real.exp_add,neg_mul,neg_add_cancel,Real.exp_zero,mul_one]

include per
theorem switch_weight (U : Field G N) :
    compensated β B U * cutSeed β U = boosted β U * density β B U := by
  rw [at_residual β per]
  simp only [boosted,cutSeed,cut,loss_gain,panel,mul_add,Real.exp_add]
  ring

include bp small
theorem boost_point (U : Field G N) :
    compensated β B U * cutSeed β U ≤
      β^3 * (insertion U * density β B U) + 8*β^4 * density β B U := by
  rw [switch_weight β per]
  have h := mul_le_mul_of_nonneg_right (abs_le.mp (boost_error β bp small U)).2
    (show 0 ≤ density β B U from (Real.exp_pos _).le)
  linarith only [h]

include size
theorem boost_total :
    (∫ U, compensated β B U * seed U ∂base G N) ≤
      β^3 * (∫ U, insertion U * density β B U ∂base G N) +
      8*β^4 * total (density (N:=N) β B) := by
  have c := density_cont β per bp
  have i {F : Fn N} (d : Continuous F) : Integrable F (base G N) :=
    d.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have s := seed_cont per size
  have j : Integrable (fun U => insertion U * density β B U) (base G N) := i (insertion_cont.mul c)
  unfold total
  rw [← triple_cut β per size bp,← integral_const_mul,← integral_const_mul,
    ← integral_add (j.const_mul _) ((i c).const_mul _)]
  exact integral_mono (i ((compensated_cont β per bp).mul (cutSeed_cont β s)))
    ((j.const_mul _).add ((i c).const_mul _)) (boost_point β per bp small)

theorem boost_sign :
    (∫ U, compensated β B U * seed U ∂base G N) ≤
      -1/40000 * β^3 * total (density (N:=N) β B) := by
  have p : 0 ≤ total (density (N:=N) β B) := integral_nonneg (fun _ => (Real.exp_pos _).le)
  have h := mul_le_mul_of_nonneg_left (residual_bound β per size bp small) (pow_nonneg bp 3)
  refine (boost_total β per size bp small).trans ?_
  have q : -5/32768 + 8 * β ≤ -1/40000 := by linarith only [small]
  have t := mul_le_mul_of_nonneg_right q (mul_nonneg (pow_nonneg bp 3) p)
  linarith only [h,t]


#print axioms loss_gain
#print axioms switch_weight
#print axioms boost_point
#print axioms boost_total
#print axioms boost_sign
end Seam
end ObliqueWilson.Time.Staple.Radius
