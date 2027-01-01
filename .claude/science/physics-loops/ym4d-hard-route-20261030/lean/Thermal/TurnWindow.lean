import Thermal.WindingTail

namespace GapChain.Thermal
open Wilson Wilson.Assembly Filter ShortSteps
noncomputable section

open YangMills YangMills.Construction SeparatedTuples LimitTheorem

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem winding_negligible (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    {δ ε : ℝ} (hd : 0 < δ) (he : 0 < ε) :
    ∀ᶠ j in atTop, ∀ t : ℕ, δ ≤ mesh L K j * period t →
      ∀ hv : (testCube t).Valid,
        let β := betaAt L M (K j) g₀
        let full := squareSum (faceOrder hv) (faceOrder hv) _
          (cylinder_strict β (testCube t) t)
        let part := squareSum (localOrder hv) (localOrder hv) _
          (cylinder_strict β (testCube t) t)
        part ≤ full ∧ full ≤ part + ε * Z β (period t) (testCube t) := by
  let H := min (1/4:ℝ) (ε/16)
  have hp : 0 < H := by unfold H; positivity
  have hu : H ≤ 1/4 := min_le_left _ _
  have hb : 64*H^2 ≤ ε := by nlinarith [show H ≤ ε/16 from min_le_right _ _]
  filter_upwards [beta_fits hL hw (by norm_num : (0:ℝ) < 108) (mul_pos hp hd)] with j hj
  intro t ht hv β full part
  unfold full part β
  have ha := mesh_pos (by have := hL.2; omega : 0 < L) K j
  have hm : 108 * betaAt L M (K j) g₀ ≤ H * period t := by
    apply le_of_mul_le_mul_left _ ha
    linarith only [hj,mul_le_mul_of_nonneg_left ht hp.le]
  constructor
  · rw [order_split hv]
    exact prefix_squares (cylinder_strict (betaAt L M (K j) g₀) (testCube t) t) _ _
  · exact (winding_tail (hw.inputs.beta_pos j) hv hp hu hm).trans
      (add_le_add le_rfl (mul_le_mul_of_nonneg_right hb (partition_pos _ _).le))

theorem window_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    {δ T : ℝ} (hd : 0 < δ) (hT : 0 < T)
    (hp : ∃ᶠ j in atTop, ∃ t : ℕ, 800 ≤ period t ∧ δ ≤ mesh L K j * period t ∧
      mesh L K j * ((period t:ℝ)+4) ≤ T ∧ ∃ hv : (testCube t).Valid,
      2800 * squareSum (localOrder hv) (localOrder hv) _
        (cylinder_strict (betaAt L M (K j) g₀) (testCube t) t) ≤
          Z (betaAt L M (K j) g₀) (period t) (testCube t)) :
    HasMassGap (centredOf S) (Real.log 2 / T) ∧ HasUniqueVacuum (centredOf S) := by
  apply fixed_local_gap hL hw.inputs hT
  refine (hp.and_eventually (beta_fits hL hw (by norm_num : (0:ℝ) < 55296) hd)).mono ?_
  rintro j ⟨⟨t,hn,hl,ht,he⟩,hj⟩
  have ha := mesh_pos (by have := hL.2; omega : 0 < L) K j
  exact ⟨t,hn,ht,le_of_mul_le_mul_left (hj.trans hl) ha,he⟩

#print axioms winding_negligible
#print axioms window_gap
end
end GapChain.Thermal
