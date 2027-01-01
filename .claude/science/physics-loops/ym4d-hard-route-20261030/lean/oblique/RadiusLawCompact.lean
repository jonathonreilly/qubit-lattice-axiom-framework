import RadiusLawCharacter

/-! Compactness in the product topology uses only the bounds and the finite quadratic inequalities. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law

theorem all_closed {X : Type*} [TopologicalSpace X] {ι : Sort*} {P : X → ι → Prop}
    (h : ∀ i, IsClosed {x | P x i}) : IsClosed {x | ∀ i, P x i} := by
  rw [Set.ofPred_forall]
  exact isClosed_iInter h

theorem continuous_form {ι : Type} [Fintype ι] (c s : ι → ℝ) (t : ℝ) :
    Continuous (fun f : ℝ → ℝ => form c f s t) := by
  refine continuous_finsetSum _ fun i _ => continuous_finsetSum _ fun j _ => ?_
  exact continuous_const.mul (continuous_apply _)

theorem family_closed : IsClosed family := by
  have g : {f | Good f} =
      {f : ℝ → ℝ | ∀ x, f x ∈ Set.Icc (0:ℝ) 1} ∩
      {f : ℝ → ℝ | ∀ x, x < 0 → f x = 0} ∩
      {f : ℝ → ℝ | ∀ (ι : Type) [Fintype ι] (c s : ι → ℝ), (∀ i, 0 ≤ s i) →
        ∀ t : ℝ, 0 ≤ t → 0 ≤ form c f s t} := by
    ext f
    exact ⟨fun p => ⟨⟨p.range,p.neg⟩,p.gram⟩,fun p => ⟨p.1.1,p.1.2,p.2⟩⟩
  change IsClosed ({f | Good f} ∩ {f : ℝ → ℝ | f 0 = 1})
  rw [g]
  refine IsClosed.inter (IsClosed.inter (IsClosed.inter ?_ ?_) ?_)
    (isClosed_eq (continuous_apply _) continuous_const)
  · exact all_closed fun x => isClosed_Icc.preimage (continuous_apply x)
  · exact all_closed fun x => all_closed fun _ => isClosed_eq (continuous_apply x) continuous_const
  exact all_closed fun ι => all_closed fun inst => all_closed fun c => all_closed fun s =>
    all_closed fun _ => all_closed fun t => all_closed fun _ =>
      isClosed_le continuous_const (continuous_form c s t)

theorem compact_family : IsCompact family := by
  apply (isCompact_Icc (a:=(0:ℝ → ℝ)) (b:=fun _ => 1)).of_isClosed_subset family_closed
  exact fun _ p => ⟨fun x => (p.1.range x).1,fun x => (p.1.range x).2⟩

#print axioms all_closed
#print axioms continuous_form
#print axioms family_closed
#print axioms compact_family
end ObliqueWilson.Time.Staple.Radius.Channel.Law
