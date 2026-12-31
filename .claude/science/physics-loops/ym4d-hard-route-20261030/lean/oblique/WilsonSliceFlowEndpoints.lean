import WilsonSliceFlowBalance

/-!
The entropy reference involves the backward amplitude.
The upper estimate costs only a logarithm of the squared kernel norm.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Flow
open Fold Wave Transfer

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]

theorem scalar_lower {x y : ℝ} (hx : 0 < x) (hy : 0 < y) :
    -(y*y) ≤ (x * (Real.log x - Real.log y)) * y := by
  have h := Real.log_le_sub_one_of_pos (div_pos hy hx)
  rw [Real.log_div hy.ne' hx.ne',le_sub_iff_add_le,le_div_iff₀ hx] at h
  linarith only [mul_le_mul_of_nonneg_right h hy.le,mul_pos hx hy]

theorem scalar_upper {x y B : ℝ} (hx : 0 < x) (hy : 0 < y) (hb : 0 < B) :
    (x * (Real.log x - Real.log y)) * y ≤ Real.log B*(x*y) + B⁻¹*(x*x) := by
  have h := Real.log_le_sub_one_of_pos (div_pos hx (mul_pos hb hy))
  rw [Real.log_div hx.ne' (mul_pos hb hy).ne',Real.log_mul hb.ne' hy.ne',
    le_sub_iff_add_le,le_div_iff₀ (mul_pos hb hy)] at h
  apply le_of_mul_le_mul_left _ hb
  rw [mul_add B,mul_inv_cancel_left₀ hb.ne']
  linarith only [mul_le_mul_of_nonneg_right h hx.le,mul_pos (mul_pos hx hb) hy]

variable {f v : Obs G N} {U : PairKernel G N} {B : ℝ}
  (pf : Pos f) (pv : Pos v) (pu : Strict U)

theorem tensor_hs (f v : Obs G N) : hs (tensor f v) = ip f f * ip v v := by
  change (∫ p, tensor f v p * tensor f v p ∂(base G N).prod (base G N)) =
    (∫ x, f x * f x ∂base G N)*(∫ y, v y * v y ∂base G N)
  rw [← integral_prod_mul]
  apply integral_congr_ae
  filter_upwards with p
  change f p.1*v p.2*(f p.1*v p.2) = _
  ring

include pf pv pu

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem log_tensor (z : Field G N × Field G N) :
    ratio f v U z = Real.log (U z) - Real.log (tensor f v z) := by
  have t := ratio_eq pf pv pu z.1 z.2
  change ratio f v U z = Real.log (U z) - Real.log (f z.1*v z.2)
  rw [Real.log_mul (pf _).ne' (pv _).ne',← sub_sub]
  exact t

theorem entropy_lower : -(ip f f * ip v v) ≤ entropy f v U := by
  have a : -(tensor f v) ≤ U * ratio f v U := by
    intro z
    have q : 0 < tensor f v z := mul_pos (pf _) (pv _)
    apply le_of_mul_le_mul_right _ q
    change -(tensor f v z) * tensor f v z ≤ (U z * ratio f v U z) * tensor f v z
    rw [log_tensor pf pv pu,neg_mul]
    exact scalar_lower (pu z) q
  have t := mono (tensor f v) (fun _ => (mul_pos (pf _) (pv _)).le) a
  rw [map_neg,← hs,tensor_hs,interchange (tensor f v) _,tensor_pair] at t
  exact t

theorem entropy_upper (hb : 0 < B) :
    entropy f v U ≤ Real.log B * ip f (act U v) + B⁻¹ * hs U := by
  have a : (ratio f v U) * tensor f v ≤
      Real.log B • tensor f v + B⁻¹ • U := by
    intro z
    have q : 0 < tensor f v z := mul_pos (pf _) (pv _)
    apply le_of_mul_le_mul_left _ (pu z)
    change U z * (ratio f v U z*tensor f v z) ≤ U z *
      (Real.log B * tensor f v z + B⁻¹ * U z)
    rw [log_tensor pf pv pu]
    linarith only [scalar_upper (pu z) q hb]
  have t := mono U (fun z => (pu z).le) a
  rw [map_add,map_smul,map_smul,smul_eq_mul,smul_eq_mul,tensor_pair] at t
  refine le_trans (le_of_eq ?_) t
  rw [entropy,← tensor_pair]
  apply integral_congr_ae
  filter_upwards with z
  change tensor f v z * (U z * ratio f v U z) = ratio f v U z * tensor f v z * U z
  ring

#print axioms tensor_hs
#print axioms entropy_lower
#print axioms entropy_upper
end ObliqueWilson.Time.Flow
