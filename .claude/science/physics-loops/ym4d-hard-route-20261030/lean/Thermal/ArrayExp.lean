import Thermal.GramArray

namespace GapChain.Thermal
open Kernel Filter Topology
noncomputable section
variable {X I J : Type*} [TopologicalSpace X] [CompactSpace X]

theorem array_add {A B : Blocks X I} (hA : ArrayGram A) (hB : ArrayGram B) :
    ArrayGram (A+B) := by
  have hc : Continuous (fun p : Blocks X I × Blocks X I => p.1+p.2) := by fun_prop
  have hh : (A,B) ∈ closure ({C | ArraySum C} ×ˢ {D : Blocks X I | ArraySum D}) := by
    rw [closure_prod_eq]
    exact ⟨hA,hB⟩
  refine (isClosed_closure.preimage hc).closure_subset_iff.mpr ?_ hh
  rintro ⟨C,D⟩ ⟨hC,hD⟩
  exact subset_closure (ArraySum.add hC hD)

theorem array_sum [Fintype J] (A : J → Blocks X I) (h : ∀ j, ArrayGram (A j)) :
    ArrayGram (∑ j, A j) := by
  classical
  generalize (Finset.univ : Finset J) = t
  induction t using Finset.induction_on with
  | empty => rw [Finset.sum_empty]; exact subset_closure ArraySum.zero
  | insert j t hj ih => rw [Finset.sum_insert hj]; exact array_add (h _) ih

omit [CompactSpace X] in
theorem array_one : ArrayGram (1 : Blocks X I) := by
  convert array_atom (X := X) (I := I) (fun _ => 1) using 1
  funext i j
  ext z
  simp [blockAtom]

theorem array_smul {A : Blocks X I} (h : ArrayGram A) {c : ℝ} (hc : 0 ≤ c) :
    ArrayGram (c • A) := by
  have hh := array_mul (array_atom (fun _ : I => ContinuousMap.const X (Real.sqrt c))) h
  convert hh using 1
  funext i j
  ext z
  simp [blockAtom, Real.mul_self_sqrt hc]

theorem array_prod [Fintype J] (A : J → Blocks X I) (h : ∀ j, ArrayGram (A j)) :
    ArrayGram (∏ j, A j) := by
  classical
  generalize (Finset.univ : Finset J) = t
  induction t using Finset.induction_on with
  | empty => rw [Finset.prod_empty]; exact array_one
  | insert j t hj ih => rw [Finset.prod_insert hj]; exact array_mul (h _) ih

theorem array_exp {A : Blocks X I} (hA : ArrayGram A) :
    ArrayGram (fun i j => NormedSpace.exp (A i j)) := by
  let B (s : Finset ℕ) := ∑ n ∈ s, ((n.factorial:ℝ)⁻¹ • A^n)
  have hp (n : ℕ) : ArrayGram (A^n) := by
    induction n with
    | zero => rw [pow_zero]; exact array_one
    | succ n ih => rw [pow_succ]; exact array_mul ih hA
  apply array_limit (l := atTop) B
  · refine Eventually.of_forall fun s => ?_
    induction s using Finset.induction_on with
    | empty => simp only [B,Finset.sum_empty]; exact subset_closure ArraySum.zero
    | insert n s hn ih =>
      unfold B
      rw [Finset.sum_insert hn]
      exact array_add (array_smul (hp n) (by positivity)) ih
  intro i j
  simp only [B,Finset.sum_apply,Pi.smul_apply,Pi.pow_apply]
  exact NormedSpace.exp_series_hasSum_exp' (𝕂 := ℝ) _

#print axioms array_add
#print axioms array_sum
#print axioms array_one
#print axioms array_smul
#print axioms array_prod
#print axioms array_exp
end
end GapChain.Thermal
