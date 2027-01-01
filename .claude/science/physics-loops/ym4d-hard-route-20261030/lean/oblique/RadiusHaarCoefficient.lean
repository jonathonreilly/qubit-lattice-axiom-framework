import RadiusLeftFrame

/-! A Haar integral with arbitrary continuous weight independent of the five rotated links. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Tube
open Overlap.Two Tangent Spatial.Spin

omit [NeZero N] in
theorem insertion_cont : Continuous (insertion (N:=N)) := by
  have h (x : Site N) (a : Fin 4) (ha : a < 2) :
      Continuous (fun U : Field G N => throughTime U x a) := by
    simp_rw [temporal_trace _ _ _ ha]
    exact continuous_const.sub (face_cont G ct _)
  have c : Continuous (loopTrace (N:=N)) := ct.comp (plaquette_cont _ _ _ _)
  exact (((c.mul (h 0 0 (by decide))).mul (h _ 1 (by decide))).mul
    (h _ 0 (by decide))).mul ((clover N).continuous.comp (move_cont _))

omit [NeZero N] in
theorem insertion_bound (U : Field G N) : |insertion U| ≤ 2 := by
  have z (x) : |G.normalizedRealTrace x| ≤ 1 := su_bound 2 (by decide) x
  have a : |loopTrace U| ≤ 1 := z _
  have b (x i) : |throughTime U x i| ≤ 1 := z _
  unfold insertion
  simp only [abs_mul]
  have w := mul_le_mul a (b 0 0) (abs_nonneg _) zero_le_one
  have y := mul_le_mul w (b (axisAt N 0) 1) (abs_nonneg _) (by norm_num)
  have t := mul_le_mul y (b (axisAt N 1) 0) (abs_nonneg _) (by norm_num)
  exact (mul_le_mul t (Shear.bounded (above U)) (abs_nonneg _) (by norm_num)).trans (by norm_num)

theorem haar_coefficient (hn : 4 ≤ N) {W : Field G N → ℝ} (cw : Continuous W)
    (free : ∀ U i j k u t, W (twist U i j k u t) = W U) :
    (∫ U, insertion U * W U ∂base G N) = (-3/16384) * ∫ U, W U ∂base G N := by
  rw [← average_int (F:=fun U => insertion U * W U) (insertion_cont.mul cw)]
  simp_rw [weight_out hn free]
  rw [integral_const_mul]

theorem unweighted (hn : 4 ≤ N) :
    (∫ U : Field G N, insertion U ∂base G N) = -3/16384 := by
  rw [← average_int insertion_cont]
  simp_rw [chosen hn]
  rw [integral_const,probReal_univ,one_smul]

#print axioms insertion_cont
#print axioms insertion_bound
#print axioms haar_coefficient
#print axioms unweighted
end Tube
end ObliqueWilson.Time.Staple.Radius
