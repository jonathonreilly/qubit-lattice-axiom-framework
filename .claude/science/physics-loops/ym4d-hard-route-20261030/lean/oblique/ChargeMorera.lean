import ChargeRectangle

/-! Gluing without derivatives on the seams. -/
noncomputable section
open Filter Topology Complex
namespace StressCharge.Annulus

open Set
variable {z w : ℂ} {f : ℂ → ℂ}

theorem remove_line (c : ContinuousOn f wide)
    (d : ∀ a ∈ wide, a.im ≠ 0 → DifferentiableAt ℂ f a) :
    DifferentiableOn ℂ f wide := by
  have q : IsConservativeOn f wide := by
    intro u v h
    rw [← add_eq_zero_iff_eq_neg]
    rcases le_total u.im v.im with o|o
    · exact vanish_border c d h o
    · have e : Rectangle v u = Rectangle u v := by
        rw [Rectangle,Rectangle,uIcc_comm v.re,uIcc_comm v.im]
      rw [add_comm]
      exact vanish_border c d (e.symm ▸ h) o
  exact (isConservativeOn_and_continuousOn_iff_isDifferentiableOn open_wide).mp ⟨q,c⟩

def Half (f : ℂ → ℂ) (S : Set ℂ) := ContinuousOn f S ∧ DifferentiableOn ℂ f (interior S)

theorem glue_continuous {g : ℂ → ℂ} (s : Half f south) (n : Half g north)
    (h : ∀ z ∈ wide, z.im = 0 → f z = g z) :
    DifferentiableOn ℂ (joinOrders f g) wide := by
  have hs : IsClosed {z : ℂ | z.im ≤ 0} := isClosed_le continuous_im continuous_const
  have hn : IsClosed {z : ℂ | 0 ≤ z.im} := isClosed_le continuous_const continuous_im
  have v : closure {z : ℂ | ¬z.im ≤ 0} ⊆ {z : ℂ | 0 ≤ z.im} :=
    closure_minimal (fun _ hz => le_of_not_ge hz) hn
  apply remove_line
  · apply ContinuousOn.if
    · intro a ha
      have p : a.im ≤ 0 := hs.closure_subset ha.2.1
      apply h a ha.1
      apply le_antisymm p
      by_contra! r
      exact ha.2.2 (mem_interior_iff_mem_nhds.mpr
        (continuous_im.continuousAt.eventually (ge_mem_nhds r)))
    · rw [hs.closure_eq]
      exact s.1
    · exact n.1.mono (inter_subset_inter_right _ v)
  · intro a ha m
    have u := open_wide.mem_nhds ha
    rcases lt_or_gt_of_ne m with l|l
    · have e : {z : ℂ | z.im ≤ 0} ∈ 𝓝 a :=
        continuous_im.continuousAt.eventually (ge_mem_nhds l)
      have k : a ∈ interior south := mem_interior_iff_mem_nhds.mpr (inter_mem u e)
      apply (s.2.differentiableAt (isOpen_interior.mem_nhds k)).congr_of_eventuallyEq
      filter_upwards [e] with z hz using (if_pos hz : joinOrders f g z = f z)
    · have e : {z : ℂ | 0 < z.im} ∈ 𝓝 a :=
        continuous_im.continuousAt.eventually (lt_mem_nhds l)
      have k : a ∈ interior north := mem_interior_iff_mem_nhds.mpr
        (inter_mem u (mem_of_superset e fun z hz => (show 0 < z.im from hz).le))
      apply (n.2.differentiableAt (isOpen_interior.mem_nhds k)).congr_of_eventuallyEq
      filter_upwards [e] with z hz using (if_neg (not_le.mpr hz) : joinOrders f g z = g z)

#print axioms remove_line
#print axioms glue_continuous
end StressCharge.Annulus
