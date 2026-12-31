import Thermal.LineCost

/-! Compare the three loops based at a single vertex. Compactness is
used only on triples of SU(2) matrices and eight changes of frame. -/

namespace GapChain.Thermal
open Wilson Set
noncomputable section

abbrev Triple := Fin 3 → SU2

theorem triple_mismatch (u v : Triple) (g : Bits → SU2) :
    ∃ b : Bits, ∃ i : Fin 3, g b * v i * (g b)⁻¹ ≠ signAt b i * u i := by
  by_contra! h
  have hs (i : Fin 3) : spatialSides (cube 1) i = 1 := by fin_cases i <;> rfl
  let o : Vertex (cube 1) := fun i => ⟨0, by rw [hs]; decide⟩
  let U : Slice (cube 1) := fun e => u e.2
  let V : Slice (cube 1) := fun e => v e.2
  let G (b : Bits) : Gauges (cube 1) := fun _ => g b
  have he (b : Bits) : gaugeAction (cube 1) (V,G b) = seam (cube 1) b * U := by
    funext e
    have hz : (e.1 e.2).val = 0 := by
      have hx := (e.1 e.2).isLt
      have hn := hs e.2
      omega
    have hh : seam (cube 1) b e = signAt b e.2 := by simp [seam,signAt,hz]
    rw [Pi.mul_apply,hh]
    exact h b e.2
  exact tr_dimension g fun b c hbc => different_traces (he b) (he c) hbc o (fun _ => rfl)

attribute [local fun_prop] continuous_halfTrace

theorem triple_cost :
    ∃ d : ℝ, 0 < d ∧ ∀ u v : Triple, ∀ g : Bits → SU2,
      d ≤ ∑ b, ∑ i, loss (g b * v i * (g b)⁻¹) (signAt b i * u i) := by
  let X := Triple × Triple × (Bits → SU2)
  let F (p : X) := ∑ b, ∑ i, loss (p.2.2 b * p.2.1 i * (p.2.2 b)⁻¹) (signAt b i * p.1 i)
  have hc : Continuous F := by
    unfold F loss X
    fun_prop
  have hp (p : X) (_ : p ∈ univ) : 0 < F p := by
    obtain ⟨b,i,hi⟩ := triple_mismatch p.1 p.2.1 p.2.2
    have hn (a c : SU2) : 0 ≤ loss a c := sub_nonneg.mpr (halfTrace_le_one _)
    refine Finset.sum_pos' (fun _ _ => Finset.sum_nonneg fun _ _ => hn _ _)
      ⟨b,Finset.mem_univ _, Finset.sum_pos' (fun _ _ => hn _ _) ⟨i,Finset.mem_univ _,?_⟩⟩
    exact sub_pos.mpr (lt_of_le_of_ne (halfTrace_le_one _) (fun e => hi (aligned e)))
  obtain ⟨d,hd,hu⟩ := isCompact_univ.exists_forall_le' hc.continuousOn hp
  exact ⟨d,hd,fun u v g => hu (u,v,g) (mem_univ _)⟩

#print axioms triple_mismatch
#print axioms triple_cost
end
end GapChain.Thermal
