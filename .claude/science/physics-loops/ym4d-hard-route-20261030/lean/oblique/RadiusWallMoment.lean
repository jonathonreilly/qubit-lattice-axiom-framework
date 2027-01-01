import RadiusWallLoss

/-! The full even moment can be paid for by a single charged mixed moment and a uniformly smaller geometric error. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

open Seam
variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)
  (bp : 0 ≤ β) {K : ℝ} (bk : β ≤ K)

include per size bp bk
theorem recovery (k : ℕ) :
    Q β (power N k) * Split.Z G N β ≤ factor K * signalMoment β B N k +
      (loss K * ((8-radius K)^k)^2) * Split.Z G N β := by
  let D := reduced β B (slots N)
  let W := fixedDensity (N:=N) β B
  let X (U : Field G N) := contrast U ^ (2*k+1) * H β N U
  let Y (U : Field G N) := (contrast U ^ k)^2
  let a := loss K * ((8-radius K)^k)^2
  have c : Continuous W := density_cont β per bp
  have d : Continuous D := (reduced_rp β per bp (slots N)).c
  have x : Continuous X := (contrast_cont.pow _).mul (H β N).continuous
  have y : Continuous Y := (contrast_cont.pow _).pow _
  have t (U : Field G N) : W U * Y U ≤ factor K * (D U * X U) + a * W U := by
    have p : 0 ≤ D U := by
      unfold D
      rw [Seam.ratio β per]
      exact mul_nonneg (Real.exp_pos _).le (Real.exp_pos _).le
    exact point_loss (t:=8-radius K) (contrast_le U) (height β U (by omega) bp bk)
      p (show 0 ≤ W U from (Real.exp_pos _).le) (Real.exp_pos _).le
      (density β per bp bk U).1 (density β per bp bk U).2 k
      (margin β (by omega) bp bk U)
  have z {F : Fn N} (e : Continuous F) : Integrable F (base G N) :=
    e.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have m := integral_mono (z (c.mul y)) (((z (d.mul x)).const_mul (factor K)).add
    ((z c).const_mul a)) t
  simp only [Pi.add_apply] at m
  rw [integral_add ((z (d.mul x)).const_mul (factor K)) ((z c).const_mul a),
    integral_const_mul,integral_const_mul] at m
  rw [← even_weight β per size k,← full_mass β per size]
  exact m

#print axioms recovery
end Surface
end ObliqueWilson.Time.Staple.Radius
