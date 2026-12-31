import WilsonPlaneEvaluation

/-! Each compactly supported family sees only a finite
polynomial in volume-independent test values and table entries. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (L K m : ℕ) [NeZero L] (β : ℝ) {k : ℕ} (f : Fin k → Point → ℝ) (D : Finset Cell)

include ct in
theorem expand (h : ∀ i, covers L K (f i) D) :
    centeredMoment G L m K β f = evaluate L K f D (table G L K m β) := by
  let N := siteCount L m K
  let a := fun (y : Fin k → ↥D) (U : Field G N) =>
    (∏ i, fluctuation G β (y i) U) * ∏ i, f i (bary L K (y i))
  have e (U : Field G N) :
      (∏ i, (smear G L m K (f i) U - ∫ V, smear G L m K (f i) V ∂law G N β)) =
        ∑ y : Fin k → ↥D, a y U := by
    unfold N
    have v (i : Fin k) := centered_sum ct L K m β (f i) D (h i)
    simp_rw [v]
    rw [Fintype.prod_sum]
    simp only [prod_mul_distrib,a]
  change (∫ U, (∏ i, (smear G L m K (f i) U -
    ∫ V, smear G L m K (f i) V ∂law G N β)) ∂law G N β) = _
  simp_rw [e]
  have b : ∀ y ∈ univ, Integrable (a y) (law G N β) :=
    fun y _ => product_integrable ct L K m β (fun i => y i) _
  rw [integral_finsetSum _ b]
  apply sum_congr rfl
  intro y _
  exact integral_mul_const _ _

omit [NeZero L] in
theorem evaluate_limit {d : Tuple → ℝ} {c : ℕ → Tuple → ℝ}
    (conv : ∀ x, Tendsto (fun t => c t x) atTop (nhds (d x))) :
    Tendsto (fun t => evaluate L K f D (c t)) atTop (nhds (evaluate L K f D d)) :=
  tendsto_finsetSum _ (fun y _ => (conv ⟨k,fun i => y i⟩).mul_const _)

#print axioms expand
#print axioms evaluate_limit
end ObliqueWilson.Time.Smeared
