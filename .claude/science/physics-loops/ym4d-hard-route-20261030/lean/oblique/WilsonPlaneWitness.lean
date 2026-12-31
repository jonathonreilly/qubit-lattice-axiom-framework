import WilsonPlaneDiagonal

/-! Agreement with a specified iterated limit on separated tensors. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave
open YangMills

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (L : ℕ) [NeZero L]
  (K : ℕ → ℕ) (β : ℕ → ℝ) (v : ℕ → ℕ → ℕ+)
  (grow : ∀ j, Tendsto (fun t => physicalSide L (v j t)) atTop atTop)
  (S : WilsonOS.Family)

def iteratedMoments (G : GaugeModel) (L : ℕ) [NeZero L] (K : ℕ → ℕ)
    (β : ℕ → ℝ) (v : ℕ → ℕ → ℕ+) (S : WilsonOS.Family) :=
  ∀ n (f : Fin n → Point → ℝ), Separated f → ∃ z : ℕ → ℂ,
    (∀ j, Tendsto (fun t => (centeredMoment G L (v j t) (K j) (β j) f : ℂ))
      atTop (nhds (z j))) ∧ Tendsto z atTop (nhds (S n (WilsonOS.tensor f)))

include ct grow in
theorem choose_diagonal (lim : iteratedMoments G L K β v S) :
    ∃ m : ℕ → ℕ+, Tendsto (fun j => physicalSide L (m j)) atTop atTop ∧
    ∀ n (f : Fin n → Point → ℝ), Separated f →
      Tendsto (fun j => (centeredMoment G L (m j) (K j) (β j) f : ℂ))
        atTop (nhds (S n (WilsonOS.tensor f))) := by
  obtain ⟨a,m,mono,large,_,all⟩ := simultaneous ct L K β v grow
  refine ⟨m,large,fun n f sep => ?_⟩
  obtain ⟨z,h,d⟩ := all n f (fun i => (sep.1 i).1.continuous) (fun i => (sep.1 i).2)
  obtain ⟨w,p,q⟩ := lim n f sep
  have eq : (fun j => (z j : ℂ)) = w := funext fun j =>
    tendsto_nhds_unique ((Complex.continuous_ofReal.tendsto _).comp (h j))
      ((p j).comp (mono j).tendsto_atTop)
  rw [← eq] at q
  have e := (Complex.continuous_ofReal.tendsto _).comp d
  simpa only [Function.comp_def,Complex.ofReal_sub,Complex.ofReal_zero,sub_add_cancel,zero_add]
    using e.add q

#print axioms choose_diagonal
end ObliqueWilson.Time.Smeared
