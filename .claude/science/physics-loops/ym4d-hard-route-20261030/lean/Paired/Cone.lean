import Quadratic

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation SpatialRank

namespace Paired
noncomputable section

/-- A cone calculation independent of the Wilson measure. -/
def multiplier (b : ℕ) (E u : ℝ) := 2 * (1 - Real.cos u) * Real.exp (-2*(b:ℝ)*E)

theorem cone_upper (b : ℕ) {E u : ℝ} (h : |u| ≤ E) :
    (b:ℝ)^2 * multiplier b E u ≤ Real.exp (-2) := by
  have he := (abs_nonneg _).trans h
  have hc : 1 - u ^ 2 / 2 ≤ Real.cos u := Real.one_sub_sq_div_two_le_cos
  have hh : 2 * (1 - Real.cos u) ≤ E^2 := by
    linarith only [hc,pow_le_pow_left₀ (abs_nonneg _) h 2,sq_abs u]
  have heq : Real.exp (-2*(b:ℝ)*E) = Real.exp (-(b:ℝ)*E)^2 := by
    rw [sq,← Real.exp_add]
    congr 1
    ring
  rw [multiplier,heq]
  apply (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right hh (sq_nonneg _)) (sq_nonneg _)).trans
  have ht := pow_le_pow_left₀ (by positivity) (energy_scale b E) 2
  rw [mul_pow,mul_pow,show Real.exp (-1)^2 = Real.exp (-2) by
    rw [sq,← Real.exp_add]; norm_num] at ht
  linarith only [ht]

/-- A sequence of modes on the cone saturates the leading constant.
There is no claim about the spectral weight of these modes. -/
theorem cone_limit :
    Tendsto (fun b : ℕ => (b:ℝ)^2 * multiplier b (1/b) (1/b))
      atTop (𝓝 (Real.exp (-2))) := by
  have hs : Tendsto (fun x : ℝ => Real.sin x / x) (𝓝[≠] 0) (𝓝 1) := by
    simpa [smul_eq_mul,div_eq_mul_inv,mul_comm] using
      (hasDerivAt_iff_tendsto_slope_zero.mp (Real.hasDerivAt_sin 0))
  have hz : Tendsto (fun b : ℕ => 1/(b:ℝ)) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop tendsto_natCast_atTop_atTop
  have hv : Tendsto (fun b : ℕ => 1/(b:ℝ)/2) atTop (𝓝[≠] 0) := by
    refine tendsto_nhdsWithin_iff.mpr ⟨by simpa using hz.div_const 2,?_⟩
    filter_upwards [eventually_gt_atTop (0:ℕ)] with b hb
    change 1/(b:ℝ)/2 ≠ 0
    positivity
  have ht := ((hs.comp hv).pow 2).mul_const (Real.exp (-2))
  rw [one_pow,one_mul] at ht
  apply ht.congr'
  filter_upwards [eventually_gt_atTop (0:ℕ)] with b hb
  have hb' : (0:ℝ) < b := by exact_mod_cast hb
  let E := 1/(b:ℝ)
  have hc : 1 - Real.cos E = 2*Real.sin (E/2)^2 := by
    have h := Real.cos_two_mul (E/2)
    rw [show 2*(E/2) = E by ring] at h
    linarith only [h,Real.sin_sq_add_cos_sq (E/2)]
  change (Real.sin (E/2) / (E/2))^2 * Real.exp (-2) = (b:ℝ)^2 * multiplier b E E
  rw [multiplier,hc,show -2*(b:ℝ)*E = -2 by unfold E; field_simp]
  unfold E
  field_simp

theorem cone_lower {c : ℝ} (hc : c < Real.exp (-2)) :
    ∀ᶠ b : ℕ in atTop, ∃ E u : ℝ, |u| ≤ E ∧ c < (b:ℝ)^2 * multiplier b E u := by
  filter_upwards [cone_limit.eventually_const_lt hc] with b hb
  exact ⟨1/b,1/b,(abs_of_nonneg (by positivity)).le,hb⟩

theorem no_exponential {r : ℝ} (hr : 0 < r) (hu : r < 1) :
    ∀ᶠ b : ℕ in atTop, ∃ E u : ℝ, |u| ≤ E ∧ 4*r^b < multiplier b E u := by
  let c := Real.exp (-2)/2
  have hc : 0 < c := by unfold c; positivity
  have ht : Tendsto (fun n : ℕ => (n:ℝ)^2 * r^n) atTop (𝓝 0) := by
    simpa only [inv_pow,div_inv_eq_mul] using
      tendsto_pow_const_div_const_pow_of_one_lt 2 ((one_lt_inv₀ hr).mpr hu)
  filter_upwards [cone_lower (half_lt_self (Real.exp_pos (-2))),ht.eventually_lt_const
    (show 0 < c/4 by positivity)] with b hb h'
  obtain ⟨E,u,he,hg⟩ := hb
  refine ⟨E,u,he,?_⟩
  apply lt_of_mul_lt_mul_left _ (sq_nonneg (b:ℝ))
  apply lt_trans _ hg
  change (b:ℝ)^2 * (4*r^b) < c
  linarith only [h']

#print axioms cone_upper
#print axioms cone_limit
#print axioms cone_lower
#print axioms no_exponential
end
end Paired
