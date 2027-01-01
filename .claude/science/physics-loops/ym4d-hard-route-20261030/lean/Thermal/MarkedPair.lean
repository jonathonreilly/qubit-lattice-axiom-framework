import Thermal.MarkedTrace

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box}

open scoped InnerProductSpace

theorem marked_pair {β : ℝ} (hb : 0 ≤ β) (n : ℕ) (p : PairFn (Slice R)) :
    markedCycle β R n p =
      ∫ z, cylinder β R n z * p z.swap ∂(sliceHaar R).prod (sliceHaar R) := by
  obtain ⟨_,b,_⟩ := exists_positive_slot_basis (transfer β R) (transfer_compact β R)
    (transfer_positive hb R)
  have hp : MemLp (fun z => (p z:ℂ)) 2 ((sliceHaar R).prod (sliceHaar R)) :=
    (Complex.continuous_ofReal.comp p.continuous).memLp_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have h := hasSum_loopProduct b 0 (cylinder_lp β R n) hp
  rw [zero_add,pow_one,cylinder_operator,← realOperator_eq _ _ hp] at h
  apply Complex.ofReal_injective
  rw [(marked_trace β n p b).unique h,← integral_complex_ofReal,
    ← (measurePreserving_finTwoArrow (sliceHaar R)).integral_comp']
  refine integral_congr_ae (ae_of_all _ fun u => ?_)
  rw [loopProduct_zero]
  simp only [Complex.ofReal_mul]
  rfl

theorem time_reverse (β : ℝ) (x y : Slice R) : temporal β R (x,y) = temporal β R (y,x) := by
  change Real.exp (-β * temporalAction (x,y)) = Real.exp (-β * temporalAction (y,x))
  suffices h : temporalAction (x,y) = temporalAction (y,x) by rw [h]
  exact Finset.sum_congr rfl fun i _ => loss_swap (y i) (x i)

theorem transfer_reverse (β : ℝ) (x y : Slice R) :
    transferKernel β R (x,y) = transferKernel β R (y,x) := by
  let a := gaugeAction R
  let ν := gaugeHaar R
  let h := halfWeight β R
  rw [transferKernel_eq_sandwich]
  change h x * h y * (∫ g, temporal β R (a (x,g.1),a (y,g.2)) ∂ν.prod ν) =
    h y * h x * (∫ g, temporal β R (a (y,g.1),a (x,g.2)) ∂ν.prod ν)
  rw [mul_comm (h x),← integral_prod_swap (fun g => temporal β R (a (y,g.1),a (x,g.2)))]
  exact congrArg (h y * h x * ·) (integral_congr_ae (ae_of_all _ fun _ => time_reverse _ _ _))

#print axioms marked_pair
#print axioms time_reverse
#print axioms transfer_reverse
end
end GapChain.Thermal
