import WallLimit

/-! Relate the measure thresholds to the open intervals missed by
a spectral set. Detection by a generating family is an explicit
hypothesis, separate from construction of a physical theory. -/
open Real Set MeasureTheory Filter
open scoped Topology
namespace Collective
noncomputable section

def spectrumCuts (S : Set ℝ) := {m : ℝ | 0 < m ∧ Disjoint S (Ioo 0 m)}

theorem detectsCuts {I : Type*} (μ : I → Measure ℝ) (S : Set ℝ)
    (spec : ∀ i, ∀ᵐ E ∂μ i, 0 ≤ E)
    (detect : ∀ U : Set ℝ, IsOpen U → (Disjoint S U ↔ ∀ i, μ i U = 0)) :
    spectrumCuts S = thresholds μ := by
  ext m
  change (0 < m ∧ Disjoint S (Ioo 0 m)) ↔ (0 < m ∧ ∀ i, aboveZero (μ i) m)
  rw [detect _ isOpen_Ioo]
  apply and_congr_right
  intro _
  apply forall_congr'
  intro i
  constructor
  · intro null
    have h : ∀ᵐ E ∂μ i, E ∉ Ioo 0 m := by
      rw [ae_iff]
      simpa only [not_not, ofPred_mem_eq] using null
    filter_upwards [spec i, h] with E pos out
    by_cases z : E = 0
    · exact Or.inl z
    · exact Or.inr (le_of_not_gt fun t => out ⟨lt_of_le_of_ne pos (Ne.symm z), t⟩)
  · intro cut
    unfold aboveZero at cut
    rw [ae_iff] at cut
    refine measure_mono_null ?_ cut
    intro E h
    exact fun bad => bad.elim (ne_of_gt h.1) (not_le.mpr h.2)

/-- Conditional spectral conclusion for the very same set S.
This theorem does not supply the Yang–Mills inputs. -/
theorem spectrumFromWalls {I : Type*} (μ : I → Measure ℝ) [∀ i, IsFiniteMeasure (μ i)]
    (S : Set ℝ) (spec : ∀ i, ∀ᵐ E ∂μ i, 0 ≤ E)
    (detect : ∀ U : Set ℝ, IsOpen U → (Disjoint S U ↔ ∀ i, μ i U = 0))
    (f r err : I → ℕ → ℕ → ℝ)
    (conv : ∀ i n, Tendsto (changeAt (f i) n) atTop (𝓝 (dropAt (μ i) n)))
    (slabBound : ∀ i n, ∀ᶠ j in atTop, |r i n j - f i n j| ≤ err i n j)
    (vanish : ∀ i n, Tendsto (err i n) atTop (𝓝 0))
    {m : ℝ} (hm : 0 < m)
    (test : ∀ i, ∃ᶠ n in atTop, noPositiveExcess (excess (r i) (exp (-m)) n))
    (a : I) {w : ℝ} (hw : 0 < w)
    (witness : ∃ᶠ j in atTop, w ≤ changeAt (r a) 1 j) :
    Disjoint S (Ioo 0 m) ∧ BddAbove (spectrumCuts S) ∧
      0 < sSup (spectrumCuts S) ∧
      sSup (spectrumCuts S) ≤ log (dropAt (μ a) 0 / dropAt (μ a) 1) := by
  have h := wallThreshold μ spec f r err conv slabBound vanish hm test a hw witness
  rw [← detectsCuts μ S spec detect] at h
  exact ⟨h.1.2,h.2⟩

#print axioms detectsCuts
#print axioms spectrumFromWalls
end
end Collective
