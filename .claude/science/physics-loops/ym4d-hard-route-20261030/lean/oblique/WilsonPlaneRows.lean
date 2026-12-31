import WilsonPlaneUniformMoment

/-! Row extraction and synchronized diagonal samples. The
spacing and temperature can be arbitrary functions of j. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (L : ℕ) [NeZero L]
  (K : ℕ → ℕ) (β : ℕ → ℝ) (v : ℕ → ℕ → ℕ+)
  (grow : ∀ j, Tendsto (fun t => physicalSide L (v j t)) atTop atTop)

def rows (G : GaugeModel) (a : ℕ → ℕ → ℕ) :=
  ∀ j, StrictMono (a j) ∧ ∃ d : Tuple → ℝ,
    ∀ x, Tendsto (fun t => table G L (K j) (v j (a j t)) (β j) x) atTop (nhds (d x))

def meets (G : GaugeModel) (a : ℕ → ℕ → ℕ) (j t : ℕ) :=
  (j:ℝ) ≤ physicalSide L (v j (a j t)) ∧
    ∀ k ≤ j, ∀ f : Fin k → Point → ℝ, (∀ i, tame j (f i)) →
    ∀ z : ℝ, Tendsto (fun t => centeredMoment G L (v j (a j t)) (K j) (β j) f)
      atTop (nhds z) →
      |centeredMoment G L (v j (a j t)) (K j) (β j) f - z| < 1 / ((j:ℝ)+1)

def tracks (G : GaugeModel) (a : ℕ → ℕ → ℕ) (b : ℕ → ℕ) :=
  ∀ j, meets L K β v G a j (b j)

include ct in
theorem choose_rows : ∃ a, rows L K β v G a := by
  have h (j : ℕ) := extract ct L (K j) (β j) (fun t => (v j t : ℕ))
  choose d a s q using h
  exact ⟨a,fun j => ⟨s j,d j,q j⟩⟩

include ct grow in
theorem choose_samples {a : ℕ → ℕ → ℕ} (u : rows L K β v G a) :
    ∃ b : ℕ → ℕ, tracks L K β v G a b := by
  refine Classical.axiomOfChoice (r:=meets L K β v G a) ?_
  intro j
  obtain ⟨s,d,q⟩ := u j
  have size := ((grow j).comp s.tendsto_atTop).eventually (eventually_ge_atTop (j:ℝ))
  have e := every_test ct L (K j) (β j) j (fun t => (v j (a j t) : ℕ))
    q (by positivity : 0 < 1/((j:ℝ)+1))
  exact (size.and e).exists

#print axioms choose_rows
#print axioms choose_samples
end ObliqueWilson.Time.Smeared
