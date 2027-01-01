import Thermal.StripRatio

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {o : Fin (N 0)} {r d : ℕ} {β w m : ℝ}
variable {ι : Type} {s : Finset ι} {A : ι → Finset (Site N)}

def stripToll (β w m : ℝ) (d : ℕ) :=
  (4*β*m+2) * (Real.exp (-(d * ribbonRate w)) + 3 * Real.exp (10*β*m - d))

def stripFits (o : Fin (N 0)) (r d : ℕ) (w m : ℝ) (E : Finset (Site N)) :=
  anchored (collar o r d E) ∧ ((collar o r d E).card:ℝ) ≤ d*w ∧
    ((collar o r 1 E).card:ℝ) ≤ m ∧ ((collar o (r+d-1) 1 E).card:ℝ) ≤ m

def stripFamily (o : Fin (N 0)) (r d : ℕ) (w m : ℝ) (s : Finset ι)
    (A : ι → Finset (Site N)) :=
  (∀ i ∈ s, stripFits o r d w m (A i)) ∧
  (∀ i ∈ s, ∀ j ∈ s, i ≠ j → stripApart (A i) (A j))

theorem strip_empty (β : ℝ) (o : Fin (N 0)) (r d : ℕ) (U : Config N) :
    endRatio β ∅ o r d U 0 := by
  have he (Y : Config N) : refit ∅ U Y = U := by funext e; simp [refit]
  intro f g _ _ _ _ _ _
  simp only [ribbonIntegral,ribbonMass,he,Pi.mul_apply,integral_const,probReal_univ,one_smul]
  rw [show density β U * (f U * g U) * density β U =
      density β U * g U * (density β U * f U) by ring,sub_self,abs_zero]

theorem strip_apart_union {E : Finset (Site N)} (h : ∀ i ∈ s, stripApart E (A i)) :
    stripApart E (s.biUnion A) := by
  intro x j hj
  by_cases he : x ∉ E ∧ step x j ∉ E
  · exact Or.inl he
  have hh := fun i hi => (h i hi x j hj).resolve_left he
  right
  simp only [Finset.mem_biUnion,not_exists,not_and]
  exact ⟨fun i hi => (hh i hi).1,fun i hi => (hh i hi).2⟩

theorem strip_single (hb : 0 < β) (hd : 0 < d)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j)
    {E : Finset (Site N)} (h : stripFits o r d w m E) :
    ∃ C : Config N → ℝ, Continuous C ∧ wilsonMean β C ≤ stripToll β w m d ∧
      ∀ U, endRatio β E o r d U (C U) := by
  obtain ⟨ha,hs,hl,hr⟩ := h
  refine ⟨collarBound β w m o r d E,?_,
    collar_bound_mean hb ((Nat.cast_nonneg _).trans hl) hN w o r d E,?_⟩
  · exact continuous_const.mul (continuous_const.add
      (continuous_const.mul (ribbon_mean_cont β E (collar_score_cont ..))))
  exact fun U _ _ hf hg cf cg pf pg => collar_ratio ha hs hb hd hl hr hf hg cf cg pf pg U

#print axioms strip_empty
#print axioms strip_apart_union
#print axioms strip_single
end
end GapChain.Thermal
