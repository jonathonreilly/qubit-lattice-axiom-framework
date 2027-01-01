import Thermal.MarkedPair
import Thermal.TimeSplit

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box}

theorem cylinder_reverse (β : ℝ) (t : ℕ) (x y : Slice R) :
    cylinder β R t (x,y) = cylinder β R t (y,x) := by
  induction t generalizing x y with
  | zero => exact transfer_reverse β x y
  | succ t ih =>
    rw [cylinder_succ,show t+1 = 0+t+1 by omega,split_cylinder]
    refine integral_congr_ae (ae_of_all _ fun z => ?_)
    change cylinder β R t (x,z) * transferKernel β R (z,y) =
      transferKernel β R (y,z) * cylinder β R t (z,x)
    rw [ih x z,transfer_reverse β z y,mul_comm]

theorem marked_slice {β : ℝ} (hb : 0 ≤ β) (t : ℕ) (p : C(Slice R,ℝ)) :
    markedCycle β R (t+t) (transferKernel β R * lastWeight p) =
      weighted (cylinder β R t) (firstWeight p) := by
  rw [marked_pair hb,weighted]
  have hi : Integrable (fun z : Slice R × Slice R =>
      cylinder β R (t+t) z * (transferKernel β R * lastWeight p) z.swap) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hj : Integrable (fun z : Slice R × Slice R => cylinder β R t z^2 * firstWeight p z)
      (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  rw [integral_prod _ hi,integral_prod _ hj]
  refine integral_congr_ae (ae_of_all _ fun x => ?_)
  have he : cylinder β R (t+t+1) (x,x) =
      ∫ y, cylinder β R t (x,y)^2 ∂sliceHaar R := by
    rw [split_cylinder]
    refine integral_congr_ae (ae_of_all _ fun y => ?_)
    change cylinder β R t (x,y) * cylinder β R t (y,x) = cylinder β R t (x,y)^2
    rw [cylinder_reverse β t y x,sq]
  rw [cylinder_succ] at he
  simp only [ContinuousMap.mul_apply,lastWeight,firstWeight,ContinuousMap.coe_mk,
    Prod.swap_prod_mk,← mul_assoc,integral_mul_const,he]

theorem weighted_sides (β : ℝ) (t : ℕ) (p : C(Slice R,ℝ)) :
    weighted (cylinder β R t) (lastWeight p) =
      weighted (cylinder β R t) (firstWeight p) := by
  have h : reverseEnds (cylinder β R t) = cylinder β R t := by
    ext ⟨x,y⟩
    exact cylinder_reverse β t y x
  rw [← weighted_flip,h]
  rfl

#print axioms cylinder_reverse
#print axioms marked_slice
#print axioms weighted_sides
end
end GapChain.Thermal
