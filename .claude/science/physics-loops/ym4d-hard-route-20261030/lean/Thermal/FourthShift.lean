import Thermal.MarkedGauge

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box}

theorem fourth_exp (d : ℝ) : d^4 ≤ Real.exp (2*d) + Real.exp (-(2*d)) := by
  have h := pow_le_pow_left₀ (by positivity : 0 ≤ 2+d^2) (square_exp_add d) 2
  rw [add_sq (Real.exp _) _,mul_assoc 2,← Real.exp_add,add_neg_cancel,Real.exp_zero,
    ← Real.exp_nat_mul,← Real.exp_nat_mul] at h
  push_cast at h
  rw [mul_neg] at h
  linarith only [h,sq_nonneg d]

theorem fourth_shift (x y : ℝ) :
    (x-y)^4 ≤ Real.exp 2 * (Real.exp (2*(x-y)-2^2/2) + Real.exp (2*(y-x)-2^2/2)) := by
  rw [mul_add,← Real.exp_add,← Real.exp_add,
    show (2:ℝ)+(2*(x-y)-2^2/2) = 2*(x-y) by ring,
    show (2:ℝ)+(2*(y-x)-2^2/2) = -(2*(x-y)) by ring]
  exact fourth_exp _

def coordFourth (β : ℝ) (j : Coord R) : PairFn (Slice R) :=
  ⟨fun z => (linkCoord β j z.1 - linkCoord β j z.2)^4,by fun_prop⟩

theorem marked_fourth {β : ℝ} (hb : 0 ≤ β) (n : ℕ) (j : Coord R) :
    markedMean β R n (coordFourth β j * temporal β R) ≤
      2 * Real.exp 2 * Z β (n+2) R := by
  let t : Coord R → C(Slice R, ℝ) := linkCoord β
  let c := Real.exp (-β * Fintype.card (Edge R))
  let k := temporal β R
  have hg := marked_gram hb n (shiftKernel_gram 2 t j)
  have hh : markedMean β R n (coordFourth β j * k) ≤
      markedMean β R n ((2*Real.exp 2) • k - (c*Real.exp 2) • shiftKernel 2 t j) := by
    refine marked_order _ _ fun x y => ?_
    simp only [k,ContinuousMap.mul_apply,coordFourth,ContinuousMap.coe_mk,ContinuousMap.sub_apply,
      ContinuousMap.smul_apply,smul_eq_mul,shiftKernel_eq,temporal_coords hb]
    unfold t c
    linarith only [mul_le_mul_of_nonneg_right (fourth_shift (linkCoord β j x) (linkCoord β j y))
      (mul_pos (Real.exp_pos (-β * Fintype.card (Edge R)))
        (Real.exp_pos (coordDot (linkCoord β) x y))).le]
  rw [map_sub,map_smul,map_smul,smul_eq_mul,smul_eq_mul] at hh
  unfold k at hh
  rw [marked_temporal] at hh
  exact hh.trans (sub_le_self _ (mul_nonneg (mul_pos (Real.exp_pos _) (Real.exp_pos _)).le hg))

#print axioms fourth_exp
#print axioms fourth_shift
#print axioms marked_fourth
end
end GapChain.Thermal
