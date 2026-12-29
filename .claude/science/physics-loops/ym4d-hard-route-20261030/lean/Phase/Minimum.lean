import Mathlib

open Filter MeasureTheory
open scoped Topology

namespace Phase
noncomputable section

variable {X I : Type*} [TopologicalSpace X] [CompactSpace X] [MeasurableSpace X] [BorelSpace X]
    {μ : Measure X} [IsProbabilityMeasure μ]

omit [CompactSpace X] in
theorem min_insert {F : I → X → ℝ} (hc : ∀ i, Continuous (F i))
    (hn : ∀ i x, 0 ≤ F i x)
    (hm : ∀ i j, ∃ w : ℕ → I, ∀ x, Tendsto (fun n => F (w n) x) atTop
      (𝓝 (min (F i x) (F j x))))
    {f : X → ℝ} (hf : Continuous f) (hf₀ : ∀ x, 0 ≤ f x) (hf₁ : ∀ x, f x ≤ 1)
    {b : ℝ} (h : ∀ i, b ≤ ∫ x, min (f x) (F i x) ∂μ) (i j : I) :
    b ≤ ∫ x, min (min (f x) (F i x)) (F j x) ∂μ := by
  obtain ⟨w,hw⟩ := hm i j
  simp_rw [min_assoc]
  have ht : Tendsto (fun n => ∫ x, min (f x) (F (w n) x) ∂μ) atTop
      (𝓝 (∫ x, min (f x) (min (F i x) (F j x)) ∂μ)) := by
    apply tendsto_integral_of_dominated_convergence (fun _ => 1)
      (fun n => (hf.min (hc _)).aestronglyMeasurable) (integrable_const _)
    · intro n
      refine Eventually.of_forall fun x => ?_
      rw [Real.norm_eq_abs,abs_of_nonneg (le_min (hf₀ x) (hn _ x))]
      exact (min_le_left _ _).trans (hf₁ x)
    · exact Eventually.of_forall fun x => tendsto_const_nhds.min (hw x)
  exact ge_of_tendsto ht (Eventually.of_forall fun n => h _)

theorem minimum_bound {F : I → X → ℝ} (hc : ∀ i, Continuous (F i))
    (hn : ∀ i x, 0 ≤ F i x)
    (hd : ∀ i j, ∃ (w : ℕ → I) (B : ℝ), (∀ n x, F (w n) x ≤ B) ∧
      ∀ x, Tendsto (fun n => F (w n) x) atTop (𝓝 (min (F i x) (F j x))))
    {b : ℝ} (h : ∀ i, b ≤ ∫ x, F i x ∂μ)
    (o : I) (ho : ∀ x, F o x ≤ 1) (s : Finset I) :
    ∃ f : X → ℝ, Continuous f ∧ (∀ x, f x ≤ 1) ∧ (∀ i ∈ s, ∀ x, f x ≤ F i x) ∧
      b ≤ ∫ x, f x ∂μ := by
  classical
  have hm (i j : I) : ∃ w : ℕ → I, ∀ x, Tendsto (fun n => F (w n) x) atTop
      (𝓝 (min (F i x) (F j x))) := by
    obtain ⟨w,_,_,hw⟩ := hd i j
    exact ⟨w,hw⟩
  have aux (t : Finset I) :
      ∃ f : X → ℝ, Continuous f ∧ (∀ x, 0 ≤ f x) ∧ (∀ x, f x ≤ 1) ∧
        (∀ i ∈ t, ∀ x, f x ≤ F i x) ∧ ∀ i, b ≤ ∫ x, min (f x) (F i x) ∂μ := by
    induction t using Finset.induction_on with
    | empty =>
      refine ⟨F o,hc o,hn o,ho,by simp,fun i => ?_⟩
      obtain ⟨w,B,hB,hw⟩ := hd o i
      have ht : Tendsto (fun n => ∫ x, F (w n) x ∂μ) atTop (𝓝 (∫ x, min (F o x) (F i x) ∂μ)) := by
        apply tendsto_integral_of_dominated_convergence (fun _ => B)
          (fun n => (hc _).aestronglyMeasurable) (integrable_const _)
        · intro n
          exact Eventually.of_forall fun x => by
            rw [Real.norm_eq_abs,abs_of_nonneg (hn _ _)]
            exact hB n x
        · exact Eventually.of_forall hw
      exact ge_of_tendsto ht (Eventually.of_forall fun n => h _)
    | @insert i t hi ih =>
      obtain ⟨f,hf,h₀,h₁,hf',hb⟩ := ih
      refine ⟨fun x => min (f x) (F i x),hf.min (hc i),fun x => le_min (h₀ x) (hn i x),
        fun x => (min_le_left _ _).trans (h₁ x),?_,min_insert hc hn hm hf h₀ h₁ hb i⟩
      intro j hj x
      rcases Finset.mem_insert.mp hj with rfl | hj
      · exact min_le_right _ _
      exact (min_le_left _ _).trans (hf' j hj x)
  obtain ⟨f,hf,_,h₁,hs,hb⟩ := aux s
  refine ⟨f,hf,h₁,hs,(hb o).trans ?_⟩
  exact integral_mono ((hf.min (hc o)).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    (hf.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)) fun _ => min_le_left _ _

#print axioms min_insert
#print axioms minimum_bound
end
end Phase
