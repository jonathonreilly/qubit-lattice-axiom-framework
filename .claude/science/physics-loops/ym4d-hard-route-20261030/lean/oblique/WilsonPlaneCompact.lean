import WilsonPlaneCellTable

/-! One subsequence for all centered products of lifted cells.
No assumptions on the temperature or on the initial sequence. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (L K : ℕ) [NeZero L] (β : ℝ)
include ct

theorem table_bound (m : ℕ) (x : Tuple) :
    |table G L K m β x| ≤ (2 * bound ct)^x.1 := by
  apply expectation ct β (continuous_finsetProd _ (fun i _ => fluctuation_cont ct β _))
  intro U
  rw [abs_prod]
  have h := prod_le_prod (s:=univ) (f:=fun i => |fluctuation G β (x.2 i) U|)
    (fun i _ => abs_nonneg _) (fun i _ => fluctuation_bound ct β (x.2 i) U)
  simpa only [prod_const,card_univ,Fintype.card_fin] using h

theorem extract (v : ℕ → ℕ) :
    ∃ (d : Tuple → ℝ) (a : ℕ → ℕ), StrictMono a ∧
      ∀ x, Tendsto (fun t => table G L K (v (a t)) β x) atTop (nhds (d x)) := by
  let M : Tuple → ℝ := fun x => (2 * bound ct)^x.1
  have h (t : ℕ) : table G L K (v t) β ∈ Set.Icc (-M) M :=
    ⟨fun x => (abs_le.mp (table_bound ct L K β (v t) x)).1,
      fun x => (abs_le.mp (table_bound ct L K β (v t) x)).2⟩
  obtain ⟨d,_,a,u,q⟩ := isCompact_Icc.tendsto_subseq
    (x:=fun t => table G L K (v t) β) h
  exact ⟨d,a,u,tendsto_pi_nhds.mp q⟩

#print axioms table_bound
#print axioms extract
end ObliqueWilson.Time.Smeared
