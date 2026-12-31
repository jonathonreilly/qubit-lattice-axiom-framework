import Thermal.Mismatch

/-! Place alternating centre signs on edges in direction 1, with
parity read in direction 0. Each 01 plaquette carries one minus sign. -/

namespace GapChain.Thermal
open Wilson
noncomputable section

abbrev alternates {R : Box} (e : Edge R) : Prop :=
  e.2 = 1 ∧ (e.1 0).val % 2 = 1

def twist (R : Box) : Slice R := fun e => if alternates e then centerMinus else 1

theorem flip_comm (x : SU2) : x * centerMinus = centerMinus * x := by
  apply Subtype.ext
  change x.val * (-1 : Matrix (Fin 2) (Fin 2) ℂ) = (-1) * x.val
  simp

theorem flip_inv : centerMinus⁻¹ = centerMinus := by
  apply inv_eq_of_mul_eq_one_right
  apply Subtype.ext
  change (-1 : Matrix (Fin 2) (Fin 2) ℂ) * (-1) = 1
  simp

variable {R : Box}

def toll (g : Gauges R) (e : Edge R) : ℝ :=
  1 - halfTrace (gaugeAction R (twist R,g) e * ((1:Slice R) e)⁻¹)

theorem toll_value (g : Gauges R) (x : Vertex R) (i : Fin 3) :
    toll g (x,i) = if i = 1 ∧ (x 0).val % 2 = 1 then
      2 - loss (g x) (g (spatialStep x i)) else loss (g x) (g (spatialStep x i)) := by
  by_cases h : i = 1 ∧ (x 0).val % 2 = 1
  · simp [toll,twist,gaugeAction,alternates,h,flip_comm,
      loss]
    rw [mul_assoc centerMinus, halfTrace_centerMinus]
    ring
  · simp [toll,twist,gaugeAction,alternates,h,loss]

theorem twist_same (g : Gauges R) :
    temporalAction (twist R,gaugeAction R (twist R,g)) =
    temporalAction ((1:Slice R),gaugeAction R (1,g)) := by
  unfold temporalAction
  refine Finset.sum_congr rfl fun e _ => ?_
  have hc (x : SU2) : x * twist R e = twist R e * x := by
    unfold twist
    split
    · exact flip_comm _
    · simp
  change 1 - halfTrace (g e.1 * twist R e * (g (spatialStep e.1 e.2))⁻¹ * (twist R e)⁻¹) =
    1 - halfTrace (g e.1 * 1 * (g (spatialStep e.1 e.2))⁻¹ * 1⁻¹)
  rw [mul_assoc (g e.1) (twist R e),← hc,← mul_assoc,mul_inv_cancel_right]
  simp

theorem twist_swap (g : Gauges R) :
    temporalAction (twist R,gaugeAction R ((1:Slice R),g)) =
    temporalAction ((1:Slice R),gaugeAction R (twist R,g)) := by
  unfold temporalAction
  refine Finset.sum_congr rfl fun e _ => ?_
  change 1 - halfTrace (g e.1 * 1 * (g (spatialStep e.1 e.2))⁻¹ * (twist R e)⁻¹) =
    1 - halfTrace (g e.1 * twist R e * (g (spatialStep e.1 e.2))⁻¹ * 1⁻¹)
  unfold twist
  split
  · rw [flip_inv,mul_one,inv_one,mul_one,flip_comm (g e.1),flip_comm (_ * _),mul_assoc]
  · simp

theorem step_square (x : Vertex R) :
    spatialStep (spatialStep x 0) 1 = spatialStep (spatialStep x 1) 0 := by
  funext j
  fin_cases j <;> simp [spatialStep]
  rfl

theorem loss_swap (a b : SU2) : loss a b = loss b a := by
  unfold loss
  rw [← halfTrace_inv (a*b⁻¹),mul_inv_rev,inv_inv]

theorem square_toll {δ : ℝ} (hf : ∀ a b c d : SU2,
    δ ≤ loss a b + loss c d + loss a c + (2-loss b d))
    (he : 2 ∣ spatialSides R 0) (hn : 2 ≤ spatialSides R 0) (g : Gauges R) (x : Vertex R) :
    δ ≤ toll g (x,0) + toll g (spatialStep x 1,0) + toll g (x,1) +
      toll g (spatialStep x 0,1) := by
  have hp := spatial_parity x 0 he hn
  simp only [toll_value,zero_ne_one,false_and,if_false,true_and,step_square]
  by_cases h : (x 0).val % 2 = 1
  · rw [if_pos h,if_neg (by omega : ((spatialStep x 0) 0).val % 2 ≠ 1)]
    rw [loss_swap (g x),loss_swap (g (spatialStep x 1))]
    linarith only [hf (g (spatialStep x 0)) (g x) (g (spatialStep (spatialStep x 1) 0))
      (g (spatialStep x 1))]
  · rw [if_neg h,if_pos (by omega : ((spatialStep x 0) 0).val % 2 = 1)]
    exact hf _ _ _ _

#print axioms flip_comm
#print axioms flip_inv
#print axioms toll_value
#print axioms twist_same
#print axioms twist_swap
#print axioms step_square
#print axioms loss_swap
#print axioms square_toll
end
end GapChain.Thermal
