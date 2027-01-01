import Thermal.Influence

namespace GapChain.Thermal
open MeasureTheory
noncomputable section

variable {I G X : Type*} [DecidableEq I] [Group G] [TopologicalSpace G] [TopologicalSpace X]
  [MeasurableSpace G] [OpensMeasurableSpace G] [CompactSpace G] [CompactSpace X] [FirstCountableTopology X]
  (μ : Measure G) [IsProbabilityMeasure μ] [μ.IsOpenPosMeasure] [μ.IsMulLeftInvariant] [MeasurableMul G]
  {A : Changes I G X} {f : C(X,ℝ)} {c : I → I → ℝ}

theorem mixed_bypass (hc : ∀ i j, 0 ≤ c i j) (h : mixed A f c) (k : I) :
    mixed A (averageLog μ A k f) (bypass c k) := by
  intro i j hij g l x
  have hp := bypass_pos hc k i j
  by_cases hi : i = k
  · subst i
    rw [average_invariant,average_invariant]
    linarith
  by_cases hj : j = k
  · subst j
    rw [A.swap _ _ hij,average_invariant,average_invariant]
    linarith
  rw [bypass,if_neg hj]
  suffices he : averageLog μ A k f (A.act i g (A.act j l x)) - averageLog μ A k f (A.act i g x) -
      (averageLog μ A k f (A.act j l x) - averageLog μ A k f x) ≤
        4*(c i j + c i k*c k j) by linarith only [he]
  refine free_square μ (c := c i j) (linkSection A f k x) (linkSection A f k (A.act i g x))
    (linkSection A f k (A.act j l x)) (linkSection A f k (A.act i g (A.act j l x)))
    (hc i k) (hc k j) ?_ ?_ ?_
  · intro u v
    have he := h i k hi g (v⁻¹*u) (A.act k v x)
    simp only [A.seq,mul_inv_cancel_left] at he
    simp only [linkSection,ContinuousMap.coe_mk,A.swap k i (Ne.symm hi)]
    exact he
  · intro u v
    have he := h k j (Ne.symm hj) (v⁻¹*u) l (A.act k v x)
    rw [A.swap k j (Ne.symm hj),A.seq,mul_inv_cancel_left] at he
    simp only [linkSection,ContinuousMap.coe_mk,A.swap k j (Ne.symm hj)]
    linarith only [he]
  · intro u
    simp only [linkSection,ContinuousMap.coe_mk,A.swap k i (Ne.symm hi),A.swap k j (Ne.symm hj)]
    linarith only [h i j hij g l (A.act k u x)]

def collapse (A : Changes I G X) : List I → C(X,ℝ) → C(X,ℝ)
  | [],F => F
  | k :: s,F => collapse A s (averageLog μ A k F)

theorem collapse_bounds [Fintype I] (hc : ∀ i j, 0 ≤ c i j) (h : mixed A f c)
    {u v b d : I → ℝ} (hu : ∀ i, 0 ≤ u i) (hv : ∀ i, 0 ≤ v i)
    (hb : budget c u b) (hd : budget c v d)
    {s : List I} (hs : ∀ k ∈ s, b k ≤ u k ∧ d k ≤ v k) :
    ∃ e : I → I → ℝ, (∀ i j, 0 ≤ e i j) ∧ mixed A (collapse μ A s f) e ∧
      budget e u b ∧ budget e v d := by
  induction s generalizing c f with
  | nil => exact ⟨c,hc,h,hb,hd⟩
  | cons k s ih =>
    obtain ⟨h₁,h₂⟩ := hs k (by simp)
    exact ih (bypass_pos hc k) (mixed_bypass μ hc h k)
      (bypass_budget hc hu hb h₁) (bypass_budget hc hv hd h₂)
      (fun i hi => hs i (by simp [hi]))

#print axioms mixed_bypass
#print axioms collapse_bounds
end
end GapChain.Thermal
