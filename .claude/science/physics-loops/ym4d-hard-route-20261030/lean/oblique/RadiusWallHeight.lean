import RadiusWallCauchy

/-! Approximation by the signed trace sum survives gauge averaging. Bound the norm independently of the side length. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

variable (U : Field G N) (hn : 2 ≤ N) (bp : 0 ≤ β) {K : ℝ} (bk : β ≤ K)

include hn bp
theorem error : |H β N U - 3/4 * contrast U| ≤ 1944 * β * defect U := by
  have e (V : Field G N) : contrast (sampleGauge U V) = contrast U :=
    gauge_contrast U _
  have k (V : Field G N) := current_bound β (sampleGauge U V) hn bp
  simp only [defect,e] at k
  have a : ∀ᵐ V ∂base G N, ‖current β N (sampleGauge U V) - 3/4*contrast U‖ ≤
      1944 * β * defect U := by
    filter_upwards with V
    rw [Real.norm_eq_abs]
    exact k V
  have r := norm_integral_le_of_norm_le_const a
  have c : Continuous (fun V => current β N (sampleGauge U V)) := by
    apply (current β N).continuous.comp
    unfold sampleGauge Line.changed Fold.gauge Line.siteGauge
    fun_prop
  rw [integral_sub (c.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    (integrable_const _),integral_const,probReal_univ,one_smul,mul_one,Real.norm_eq_abs] at r
  simp only [H,project,ContinuousMap.coe_mk]
  exact r

def cap (K : ℝ) := 8+8000*K

include bk
theorem height : |H β N U| ≤ cap K := by
  have d : defect U ≤ 4 := by
    apply le_of_sq_le_sq _ (by norm_num)
    rw [defect_sq]
    linarith only [abs_nonneg (contrast U)]
  have k := (error β U hn bp).trans
    (mul_le_mul (mul_le_mul_of_nonneg_left bk (by norm_num : (0:ℝ) ≤ 1944)) d
      (Real.sqrt_nonneg _) (by linarith))
  unfold cap
  rw [abs_le]
  constructor <;> linarith only [abs_le.mp k,abs_le.mp (contrast_le U),bp,bk]

theorem bounded : Q β (H β N) ≤ cap K ^ 2 := by
  have k (V : Field G N) : H β N V * H β N V ≤ cap K ^ 2 := by
    simpa only [sq_abs,← sq] using pow_le_pow_left₀ (abs_nonneg _) (height β V hn bp bk) 2
  have t := integral_mono (mul_int (law G N β) (H β N) (H β N)) (integrable_const _) k
  rw [integral_const,probReal_univ,one_smul] at t
  exact t

#print axioms error
#print axioms height
#print axioms bounded
end Surface
end ObliqueWilson.Time.Staple.Radius
