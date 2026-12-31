import WilsonPlanePolynomial

/-! Simultaneous subsequential volume limits at fixed cutoff.
The family of test functions need not be countable. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (L K : ℕ) [NeZero L] (β : ℝ)

theorem finite_support {k : ℕ} (f : Fin k → Point → ℝ) (h : ∀ i, HasCompactSupport (f i)) :
    ∃ D : Finset Cell, ∀ i, covers L K (f i) D := by
  obtain ⟨n,t⟩ := (eventually_all.mpr fun i => box_bound L K (f i) (h i)).exists
  exact ⟨cubes n,fun i v o => mem_cubes.mpr (t i v o)⟩

include ct

theorem apply_table {d : Tuple → ℝ} (v : ℕ → ℕ)
    (q : ∀ x, Tendsto (fun t => table G L K (v t) β x) atTop (nhds (d x)))
    {k : ℕ} (f : Fin k → Point → ℝ) (D : Finset Cell) (h : ∀ i, covers L K (f i) D) :
    Tendsto (fun t => centeredMoment G L (v t) K β f) atTop (nhds (evaluate L K f D d)) := by
  simp_rw [fun t => expand ct L K (v t) β f D h]
  exact evaluate_limit L K f D (c:=fun t => table G L K (v t) β) q

theorem inner (v : ℕ → ℕ) :
    ∃ a : ℕ → ℕ, StrictMono a ∧ ∀ (k : ℕ) (f : Fin k → Point → ℝ),
      (∀ i, HasCompactSupport (f i)) →
      ∃ z : ℝ, Tendsto (fun t => centeredMoment G L (v (a t)) K β f) atTop (nhds z) := by
  obtain ⟨d,a,u,q⟩ := extract ct L K β v
  refine ⟨a,u,fun k f h => ?_⟩
  obtain ⟨D,b⟩ := finite_support L K f h
  exact ⟨_,apply_table ct L K β (v ∘ a) q f D b⟩

#print axioms finite_support
#print axioms apply_table
#print axioms inner
end ObliqueWilson.Time.Smeared
