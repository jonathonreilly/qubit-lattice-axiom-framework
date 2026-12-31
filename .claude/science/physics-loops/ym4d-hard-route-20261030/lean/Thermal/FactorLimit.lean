import Thermal.Near
import Thermal.Toll

/-! Uniform obstruction to pointwise rank-one comparison on even
spatial cubes at large β. Both factors are arbitrary real functions. -/

namespace GapChain.Thermal
open Wilson MeasureTheory Filter
noncomputable section

theorem mixed_bound {δ β : ℝ} (hβ : 0 ≤ β) (hf : ∀ a b c d : SU2,
    δ ≤ loss a b + loss c d + loss a c + (2-loss b d)) {R : Box}
    (he : 2 ∣ spatialSides R 0) (hn : 2 ≤ spatialSides R 0) :
    averageLink β 1 (twist R) ≤ Real.exp (-β * (δ/2 * Fintype.card (Vertex R))) := by
  unfold averageLink
  have hi : Integrable (fun g => temporal β R ((1:Slice R),gaugeAction R (twist R,g)))
      (gaugeHaar R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  exact (integral_mono hi (integrable_const _)
    (fun g => Real.exp_le_exp.mpr
      (mul_le_mul_of_nonpos_left (total_toll hf he hn g) (neg_nonpos.mpr hβ)))).trans_eq
        (by simp)

theorem large_contrast : ∀ᶠ β : ℝ in atTop, ∀ R : Box,
    2 ∣ spatialSides R 0 → 2 ≤ spatialSides R 0 →
    Real.exp (1/8*β*Fintype.card (Vertex R)) * averageLink β 1 (twist R) ≤
      averageLink β (1:Slice R) 1 := by
  obtain ⟨s,hm,hp,hs⟩ := near_one (δ := 1) zero_lt_one
  filter_upwards [eventually_ge_atTop 0,eventually_ge_atTop (-Real.log (linkHaar.real s)/(1/8))]
    with β hβ hu
  intro R he hn
  refine (mul_le_mul_of_nonneg_left (mixed_bound hβ frustrated he hn)
    (Real.exp_pos _).le).trans (le_trans ?_ (diagonal_bound hβ hm hs R))
  rw [← Real.exp_add,← Real.exp_log hp,← Real.exp_nat_mul,← Real.exp_add,Real.exp_le_exp]
  have hh := (div_le_iff₀ (show (0:ℝ) < 1/8 by norm_num)).mp hu
  linarith only [mul_le_mul_of_nonneg_right hh
    (Nat.cast_nonneg (α := ℝ) (Fintype.card (Vertex R)))]

theorem compare_four {β r : ℝ} (hr : 0 ≤ r) {R : Box} {p q : Slice R → ℝ}
    (h : ∀ u v, r * transferKernel β R (u,v) ≤ p u * q v ∧
      p u * q v ≤ 2 * transferKernel β R (u,v)) :
    r * averageLink β (1:Slice R) 1 ≤ 2 * averageLink β 1 (twist R) := by
  let P := fun u => p u / halfWeight β R u
  let Q := fun u => q u / halfWeight β R u
  have hh (u v) : r * averageLink β u v ≤ P u * Q v ∧ P u * Q v ≤ 2 * averageLink β u v := by
    have hw : 0 < halfWeight β R u * halfWeight β R v :=
      mul_pos (Real.exp_pos _) (Real.exp_pos _)
    have hv := h u v
    rw [kernel_factor] at hv
    unfold P Q
    rw [div_mul_div_comm,le_div_iff₀ hw,div_le_iff₀ hw]
    constructor <;> linarith only [hv.1,hv.2]
  have hd : averageLink β (twist R) (twist R) = averageLink β (1:Slice R) 1 := by
    unfold averageLink
    refine integral_congr_ae (Eventually.of_forall fun g => ?_)
    exact congrArg (fun x => Real.exp (-β*x)) (twist_same g)
  have hm : averageLink β (twist R) 1 = averageLink β 1 (twist R) := by
    unfold averageLink
    refine integral_congr_ae (Eventually.of_forall fun g => ?_)
    exact congrArg (fun x => Real.exp (-β*x)) (twist_swap g)
  have hp (u v) : 0 ≤ P u * Q v :=
    (mul_nonneg hr (average_pos β u v).le).trans (hh u v).1
  have hl := mul_le_mul (hh 1 1).1 (hh (twist R) (twist R)).1
    (mul_nonneg hr (average_pos ..).le) (hp _ _)
  have hu := mul_le_mul (hh 1 (twist R)).2 (hh (twist R) 1).2
    (hp _ _) (mul_nonneg (by norm_num) (average_pos ..).le)
  rw [hd] at hl
  rw [hm] at hu
  apply (sq_le_sq₀ (mul_nonneg hr (average_pos ..).le)
    (mul_nonneg (by norm_num) (average_pos ..).le)).mp
  linarith only [hl,hu]

theorem rank_one_limit : ∀ᶠ β : ℝ in atTop,
    ∀ R : Box, 2 ∣ spatialSides R 0 → 2 ≤ spatialSides R 0 →
    ∀ (r : ℝ) (p q : Slice R → ℝ), 0 ≤ r →
      (∀ u v, r * transferKernel β R (u,v) ≤ p u * q v ∧
        p u * q v ≤ 2 * transferKernel β R (u,v)) →
      r ≤ 2 * Real.exp (-(1/8*β*Fintype.card (Vertex R))) := by
  filter_upwards [large_contrast] with β hb
  intro R he hn r p q hr hh
  have hu := (mul_le_mul_of_nonneg_left (hb R he hn) hr).trans (compare_four hr hh)
  rw [← mul_assoc] at hu
  rw [Real.exp_neg,← div_eq_mul_inv,le_div_iff₀ (Real.exp_pos _)]
  exact le_of_mul_le_mul_right hu (average_pos ..)

#print axioms mixed_bound
#print axioms large_contrast
#print axioms compare_four
#print axioms rank_one_limit
end
end GapChain.Thermal
