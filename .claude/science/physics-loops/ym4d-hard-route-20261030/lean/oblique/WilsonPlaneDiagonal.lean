import WilsonPlaneRows

/-! A common diagonal from any family of diverging volume
sequences. This gives agreement with the inner limits with
an absolute error tending to zero, even when they diverge. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (L : ℕ) [NeZero L]
  (K : ℕ → ℕ) (β : ℕ → ℝ) (v : ℕ → ℕ → ℕ+)
  (grow : ∀ j, Tendsto (fun t => physicalSide L (v j t)) atTop atTop)

include ct grow

theorem simultaneous :
    ∃ (a : ℕ → ℕ → ℕ) (m : ℕ → ℕ+),
      (∀ j, StrictMono (a j)) ∧
      Tendsto (fun j => physicalSide L (m j)) atTop atTop ∧
      (∀ j, ∃ t, m j = v j (a j t)) ∧
      ∀ (k : ℕ) (f : Fin k → Point → ℝ), (∀ i, Continuous (f i)) →
      (∀ i, HasCompactSupport (f i)) → ∃ z : ℕ → ℝ,
      (∀ j, Tendsto (fun t => centeredMoment G L (v j (a j t)) (K j) (β j) f)
        atTop (nhds (z j))) ∧
      Tendsto (fun j => centeredMoment G L (m j) (K j) (β j) f - z j) atTop (nhds 0) := by
  obtain ⟨a,h⟩ := choose_rows ct L K β v
  obtain ⟨b,p⟩ := choose_samples ct L K β v grow h
  let m := fun j => v j (a j (b j))
  refine ⟨a,m,fun j => (h j).1,?_,fun j => ⟨b j,rfl⟩,fun k f c s => ?_⟩
  · exact tendsto_atTop_mono (fun j => (p j).1) tendsto_natCast_atTop_atTop
  have one (j : ℕ) : ∃ z : ℝ, Tendsto
      (fun t => centeredMoment G L (v j (a j t)) (K j) (β j) f) atTop (nhds z) := by
    obtain ⟨d,q⟩ := (h j).2
    obtain ⟨D,r⟩ := finite_support L (K j) f s
    exact ⟨_,apply_table ct L (K j) (β j) (fun t => (v j (a j t) : ℕ)) q f D r⟩
  choose z hz using one
  refine ⟨z,hz,Metric.tendsto_nhds.mpr ?_⟩
  intro ε ep
  have t : Tendsto (fun j : ℕ => 1/((j:ℝ)+1)) atTop (nhds 0) :=
    tendsto_one_div_add_atTop_nhds_zero_nat
  filter_upwards [fits_tests f c s,t.eventually (gt_mem_nhds ep)] with j u e
  rw [Real.dist_eq,sub_zero]
  exact ((p j).2 k u.1 f u.2 (z j) (hz j)).trans e

#print axioms simultaneous
end ObliqueWilson.Time.Smeared
