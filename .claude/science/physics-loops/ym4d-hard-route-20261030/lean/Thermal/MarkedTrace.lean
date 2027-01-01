import Thermal.MarkedCycle

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box}

open scoped InnerProductSpace

theorem marked_trace (β : ℝ) (n : ℕ) (p : PairFn (Slice R))
    {ι : Type*} (b : HilbertBasis ι ℂ (Space (sliceHaar R))) :
    HasSum (fun i => ⟪b i,(realOperator (sliceHaar R) p * transfer β R ^ (n+1)) (b i)⟫_ℂ)
      (markedCycle β R n p : ℂ) := by
  have hp : MemLp (fun z => (p z:ℂ)) 2 ((sliceHaar R).prod (sliceHaar R)) :=
    (Complex.continuous_ofReal.comp p.continuous).memLp_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  rw [realOperator_eq _ _ hp,transfer,realOperator_eq _ _ (transferKernel_memLp β R)]
  change HasSum _ ((∫ u, spine β n u * p (u (Fin.last _),u 0)
    ∂copies (sliceHaar R) (n+2) : ℝ) : ℂ)
  rw [← integral_complex_ofReal]
  simpa only [spine,loopProduct,pathProduct,Complex.ofReal_prod,Complex.ofReal_mul]
    using hasSum_loopProduct b n (transferKernel_memLp β R) hp

theorem marked_positive {β : ℝ} (hb : 0 ≤ β) (n : ℕ) (p : PairFn (Slice R))
    (hp : (realOperator (sliceHaar R) p).IsPositive) : 0 ≤ markedCycle β R n p := by
  let T := transfer β R
  let A := realOperator (sliceHaar R) p
  obtain ⟨w,b,j,_,he,h₀⟩ := exists_positive_slot_basis T (transfer_compact β R)
    (transfer_positive hb R)
  have h := (RCLike.reCLM : ℂ →L[ℝ] ℝ).hasSum (marked_trace β n p b)
  have hl (i : w) : 0 ≤ (⟪b i,(A*T^(n+1)) (b i)⟫_ℂ).re := by
    rw [mul_apply_eq_comp]
    by_cases hi : i ∈ Set.range j
    · obtain ⟨k,rfl⟩ := hi
      rw [pow_apply_eigenvector T (he k),map_smul,inner_smul_right,
        ← Complex.ofReal_pow,Complex.mul_re,Complex.ofReal_re,Complex.ofReal_im,zero_mul,sub_zero]
      exact mul_nonneg (pow_nonneg k.1.property.le _) (hp.re_inner_nonneg_right _)
    rw [pow_succ,mul_apply_eq_comp,h₀ i hi,map_zero,map_zero,inner_zero_right]
    exact le_rfl
  apply ge_of_tendsto h
  exact Filter.Eventually.of_forall fun _ => Finset.sum_nonneg fun i _ => hl i

#print axioms marked_trace
#print axioms marked_positive
end
end GapChain.Thermal
