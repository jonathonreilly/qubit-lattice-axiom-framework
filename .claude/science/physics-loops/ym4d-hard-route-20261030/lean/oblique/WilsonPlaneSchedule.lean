import WilsonPlaneScaleChoice

/-! Use the scaling limit directly. The sequence need not
be a least root trajectory for this implication. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N]
open Filter

variable (L : ℕ) (h : 1 < L) (K : ℕ → ℕ) (g : ℕ → ℝ)
  (up : Tendsto K atTop atTop) {a : ℝ} (ap : 0 < a)
  (scaling : Tendsto (fun j => g j ^ 2 * (K j : ℝ) * Real.log (L:ℝ)) atTop (nhds a))

include h up ap scaling in
theorem linear_beta :
    ∃ b : ℝ, ∀ᶠ j in atTop, 1 ≤ (g j ^ 2)⁻¹ ∧ (g j ^ 2)⁻¹ ≤ b * K j := by
  let z := Real.log (L:ℝ)
  have p : 0 < z := Real.log_pos (by exact_mod_cast h)
  have big : Tendsto (fun j => (K j:ℝ)) atTop atTop := tendsto_natCast_atTop_atTop.comp up
  refine ⟨2*z/a,?_⟩
  filter_upwards [scaling.eventually (lt_mem_nhds (show a/2 < a by linarith)),
    scaling.eventually (gt_mem_nhds (show a < 2*a by linarith)),
    big.eventually (eventually_ge_atTop (2*a/z))] with j lo hi k
  change a/2 < g j ^ 2 * (K j:ℝ) * z at lo
  change g j ^ 2 * (K j:ℝ) * z < 2*a at hi
  have a₁ : 2*a ≤ (K j:ℝ)*z := (div_le_iff₀ p).mp k
  have a₂ : 0 < g j ^ 2 := by
    by_contra! t
    have e := le_antisymm t (sq_nonneg _)
    rw [e] at lo
    linarith
  constructor
  · rw [← one_div,le_div_iff₀ a₂]
    apply le_of_mul_le_mul_right _ (by linarith only [a₁,ap] : 0 < (K j:ℝ)*z)
    linarith only [hi,a₁]
  rw [inv_le_iff_one_le_mul₀ a₂]
  field_simp
  linarith only [lo]

theorem make_slab (m n : ℕ) (large : 8 ≤ L^n) (h : 1 < L) :
    ∃ W : Slab (siteCount L m n), W.a = 5 ∧ W.opposed := by
  have a := large.trans (pow_le_pow_right₀ h.le (by omega : n ≤ m+n))
  refine ⟨⟨5,5+L^(m+n),by decide,by omega,?_⟩,rfl,?_⟩
  · unfold siteCount; omega
  simp only [Slab.opposed,siteCount]
  omega

#print axioms linear_beta
#print axioms make_slab
end ObliqueWilson.Time.Tangent
