import Mathlib

open Filter MeasureTheory
open scoped Topology

namespace Phase
noncomputable section

variable {I : Type*} [Fintype I] {X : Type*} [TopologicalSpace X] [CompactSpace X]
    [FirstCountableTopology X]

/-- Positivity on a closed part of the coefficient sphere is stable
when the test can vary with the index along every sequence. -/
theorem stable_sphere (W : Set (I → ℂ)) (hw : IsClosed W)
    (F : ℕ → X → (I → ℂ) → ℝ)
    (ht : ∀ x : X, ∀ a ∈ W, ‖a‖ = 1 →
      ∀ (m : ℕ → ℕ), Tendsto m atTop atTop →
      ∀ (y : ℕ → X), Tendsto y atTop (𝓝 x) →
      ∀ (v : ℕ → I → ℂ), Tendsto v atTop (𝓝 a) →
        ∃ r > 0, Tendsto (fun n => F (m n) (y n) (v n)) atTop (𝓝 r)) :
    ∀ᶠ n in atTop, ∀ x, ∀ a ∈ W, ‖a‖ = 1 → 0 < F n x a := by
  classical
  by_contra h
  rw [eventually_atTop] at h
  push Not at h
  choose m hm y a ha he hn using h
  have hlim : Tendsto m atTop atTop := tendsto_atTop_mono hm tendsto_id
  have hc := (isCompact_sphere (0 : I → ℂ) 1).inter_right hw
  have hh (n) : a n ∈ Metric.sphere (0 : I → ℂ) 1 ∩ W :=
    ⟨by simpa only [Metric.mem_sphere,dist_zero_right] using he n,ha n⟩
  obtain ⟨x,_,ψ,hψ,hy⟩ := isCompact_univ.tendsto_subseq (x := y) (fun _ => Set.mem_univ _)
  obtain ⟨z,hz,φ,hφ,hz'⟩ := hc.tendsto_subseq (x := a ∘ ψ) (fun n => hh (ψ n))
  have ht' := hφ.tendsto_atTop
  obtain ⟨r,hr,hr'⟩ := ht x z hz.2 (by simpa only [Metric.mem_sphere,dist_zero_right] using hz.1)
    (m ∘ ψ ∘ φ) (hlim.comp (hψ.tendsto_atTop.comp ht')) ((y ∘ ψ) ∘ φ) (hy.comp ht')
    ((a ∘ ψ) ∘ φ) hz'
  exact hr.not_ge (le_of_tendsto hr' (Eventually.of_forall fun n => hn (ψ (φ n))))

theorem stable_positive (W : Set (I → ℂ)) (hw : IsClosed W)
    (hs : ∀ c : ℂ, ∀ a ∈ W, c • a ∈ W) (F : ℕ → X → (I → ℂ) → ℝ)
    (hf : ∀ n x (c : ℂ) a, F n x (c • a) = ‖c‖^2 * F n x a)
    (ht : ∀ x : X, ∀ a ∈ W, a ≠ 0 →
      ∀ (m : ℕ → ℕ), Tendsto m atTop atTop →
      ∀ (y : ℕ → X), Tendsto y atTop (𝓝 x) →
      ∀ (v : ℕ → I → ℂ), Tendsto v atTop (𝓝 a) →
        ∃ r > 0, Tendsto (fun n => F (m n) (y n) (v n)) atTop (𝓝 r)) :
    ∀ᶠ n in atTop, ∀ x, ∀ a ∈ W, a ≠ 0 → 0 < F n x a := by
  have h := stable_sphere W hw F fun x a ha hn => ht x a ha
    (norm_ne_zero_iff.mp (by rw [hn]; exact one_ne_zero))
  filter_upwards [h] with n hn x a ha he
  let c := ((‖a‖:ℝ):ℂ)⁻¹
  have hu : ‖c • a‖ = 1 := by
    rw [norm_smul,show ‖c‖ = ‖a‖⁻¹ by simp [c],inv_mul_cancel₀ (norm_ne_zero_iff.mpr he)]
  have hp := hn x (c • a) (hs c a ha) hu
  rw [hf] at hp
  exact pos_of_mul_pos_right hp (sq_nonneg _)

#print axioms stable_sphere
#print axioms stable_positive
end
end Phase
