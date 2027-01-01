import Thermal.MarkedMove

namespace GapChain.Thermal
open Wilson Wilson.Periodic MeasureTheory
noncomputable section

variable {R : Box}

variable {N : Sides} {β : ℝ}

theorem marked_time_bound (hb : 0 ≤ β) (hN : ∀ i, 2 ≤ N i) (z : Site N) (i : Fin 3) :
    (∫ U, density β U * faceSecond β z 0 i.succ U ∂haar N) ≤
      32 * Real.exp 2 * partition β N := by
  obtain ⟨n,B,rfl⟩ : ∃ (n : ℕ) (B : Box), N = sides (n+2) B := by
    refine ⟨N 0 - 2,⟨N 1,N 2,N 3⟩,?_⟩
    funext k
    fin_cases k
    · exact (Nat.sub_add_cancel (hN 0)).symm
    all_goals rfl
  let : ∀ k, NeZero (sides (n+2) B k) := fun k => ⟨by have := hN k; omega⟩
  let x := ((site (n+2) B).symm z).2
  rw [translate_face β z (site (n+2) B (Fin.last _,x))]
  exact closing_bound hb n x i

theorem move_face_axes (β : ℝ) (σ : Equiv.Perm Dir) (z : Site (N ∘ σ))
    (i j : Dir) (hij : i ≠ j) :
    (∫ U, density β U * faceSecond β z i j U ∂haar (N ∘ σ)) =
      ∫ U, density β U * faceSecond β (siteEquiv N σ z) (σ i) (σ j) U ∂haar N := by
  rw [← (measurePreserving_relabel N σ).integral_comp'
    (fun U => density β U * faceSecond β z i j U)]
  refine integral_congr_ae (ae_of_all _ fun U => ?_)
  have he : halfTrace (transport (relabel N σ U) z i j) =
      halfTrace (transport U (siteEquiv N σ z) (σ i) (σ j)) :=
    faceTrace_relabel N σ U (z,⟨(i,j),hij⟩)
  simp only [density,action_relabel,faceSecond,he]

/-- A second moment for each single Wilson face in the full periodic law. -/
theorem wilson_face_second (hb : 0 ≤ β) (hN : ∀ i, 2 ≤ N i) (z : Site N)
    {i j : Dir} (hij : i ≠ j) :
    (∫ U, density β U * faceSecond β z i j U ∂haar N) ≤
      32 * Real.exp 2 * partition β N := by
  let σ := Equiv.swap (0:Dir) i
  have hi : σ 0 = i := Equiv.swap_apply_left _ _
  obtain ⟨k,hk⟩ := σ.surjective j
  obtain ⟨d,rfl⟩ : ∃ d : Fin 3, k = d.succ := by
    cases k using Fin.cases with
    | zero => exact (hij (hi.symm.trans hk)).elim
    | succ d => exact ⟨d,rfl⟩
  let x := (siteEquiv N σ).symm z
  have h := marked_time_bound hb (N := N ∘ σ) (fun r => hN (σ r)) x d
  rw [move_face_axes β σ x 0 d.succ (Fin.succ_ne_zero d).symm,hi,hk,
    partition_permute,show siteEquiv N σ x = z from Equiv.apply_symm_apply _ _] at h
  exact h

#print axioms marked_time_bound
#print axioms move_face_axes
#print axioms wilson_face_second
end
end GapChain.Thermal
