import WilsonPlaneAccuracy

/-! At one cutoff, all orders up to j and all tests in the
jth class share a volume threshold. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (L K : ℕ) [NeZero L] (β : ℝ) (j : ℕ)

include ct in
theorem every_test {d : Tuple → ℝ} (v : ℕ → ℕ)
    (q : ∀ x, Tendsto (fun t => table G L K (v t) β x) atTop (nhds (d x)))
    {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ t in atTop, ∀ k ≤ j, ∀ f : Fin k → Point → ℝ, (∀ i, tame j (f i)) →
      ∀ z : ℝ, Tendsto (fun u => centeredMoment G L (v u) K β f) atTop (nhds z) →
        |centeredMoment G L (v t) K β f - z| < ε := by
  let D := frame L K j
  have b : ∀ᶠ t in atTop, ∀ k ∈ range (j+1),
      totalError D j k (table G L K (v t) β) d < ε :=
    (eventually_all_finset _).mpr fun k _ =>
      (accurate D j k d (c:=fun t => table G L K (v t) β) q).eventually (gt_mem_nhds ep)
  filter_upwards [b] with t a
  intro k hk f h z y
  have r : ∀ i, covers L K (f i) D := fun i => in_frame L K j _ (h i)
  rw [tendsto_nhds_unique y (apply_table ct L K β v q f D r),expand ct L K (v t) β f D r]
  exact (controls D j k _ d L K f h).trans_lt (a k (mem_range.mpr (by omega)))

theorem fits_tests {k : ℕ} (f : Fin k → Point → ℝ)
    (c : ∀ i, Continuous (f i)) (h : ∀ i, HasCompactSupport (f i)) :
    ∀ᶠ n : ℕ in atTop, k ≤ n ∧ ∀ i, tame n (f i) :=
  (eventually_ge_atTop k).and (eventually_all.mpr (fun i => eventually_tame _ (c i) (h i)))

#print axioms every_test
#print axioms fits_tests
end ObliqueWilson.Time.Smeared
