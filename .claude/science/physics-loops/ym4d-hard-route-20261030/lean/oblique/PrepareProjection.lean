import PrepareRelations

/-! A single contraction for finitely many weak input and output
relations. Only the distinguished column is tested on the dual side. -/
noncomputable section
open Filter Topology
open scoped InnerProductSpace
namespace StressCharge.Preparation

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
open ContinuousLinearMap
variable {J : Type} [Fintype J] [DecidableEq J]
variable {G : Op H → Prop} {W X Z : J → H}

def receiver (G : Op H → Prop) (W X : J → H) : Op H := corner (relation G W X) none

theorem receiver_norm : ‖receiver G W X‖ ≤ 1 := corner_norm _ _

theorem receiver_other : Herm (1 - receiver G W X) ∧ ‖1 - receiver G W X‖ ≤ 1 := by
  rw [receiver,corner_compl]
  exact ⟨corner_herm _ _,corner_norm _ _⟩

theorem receiver_test (g : G 1) (j : J) : ‖receiver G W X (W j)‖ ≤ ‖X j‖ := by
  rw [← slot_norm (some j) (X j)]
  apply corner_cost
  apply Submodule.le_orthogonal_orthogonal
  apply Submodule.subset_span
  exact ⟨j,1,g,rfl⟩

omit [CompleteSpace H] in
theorem pack (Z : J → H) (j : Option J) :
    (∑ i, slot (some i) (Z i)) j = j.elim 0 Z := by
  change PiLp.proj 2 (fun _ : Option J => H) (𝕜 := ℂ) j (∑ i, slot (some i) (Z i)) = _
  rw [map_sum]
  cases j with
  | none => simp [slot_at]
  | some i =>
    rw [Finset.sum_eq_single i]
    · simp [slot_at]
    · intro k _ hk
      simp [slot_at,Ne.symm hk]
    · simp

theorem receiver_bound {Ω : H}
    (h : ∀ j, ∀ C : Op H, G C → ⟪C (W j),Ω⟫_ℂ = ⟪C (X j),Z j⟫_ℂ) :
    ‖(1 - receiver G W X) Ω‖ ≤ ∑ j, ‖Z j‖ := by
  let y := ∑ i, slot (some i) (Z i)
  have e : ‖-y‖ ≤ ∑ i, ‖Z i‖ := by
    rw [norm_neg]
    simpa only [slot_norm] using
      norm_sum_le (Finset.univ : Finset J) (fun i => slot (some i) (Z i))
  rw [receiver,corner_compl]
  refine (corner_cost _ _ _ ?_).trans e
  apply Submodule.le_orthogonal_orthogonal
  rw [relation_iff]
  intro j C g
  simpa [sub_neg_eq_add,slot_at,y,pack] using h j C g

#print axioms receiver_norm
#print axioms receiver_other
#print axioms receiver_test
#print axioms receiver_bound
end StressCharge.Preparation
