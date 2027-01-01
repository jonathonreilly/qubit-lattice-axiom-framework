import Thermal.PinLayer

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Kernel Wilson.Periodic
variable {R : Box} {β : ℝ} {n t : ℕ}

theorem pin_law (hb : 0 < β) (t : ℕ) (H : PairFn (Slice R)) :
    wilsonMean β (fun U => H (pinEnds t R U)) =
      weighted (cylinder β R t) H / costMass (cylinder β R t) := by
  have hp : costMass (cylinder β R t) = partition β (sides (t+t+2) R) := by
    rw [cost_eq_Z hb,show 2*(t+1) = t+t+2 by omega]
    rfl
  rw [wilsonMean,pin_layer,pin_arc_split hb.le,Nat.zero_add,hp]
  congr 1
  refine integral_congr_ae (ae_of_all _ ?_)
  rintro ⟨x,y⟩
  dsimp only [Prod.swap_prod_mk]
  rw [cylinder_reverse β t y x,sq,mul_assoc]

theorem pin_height_mid (R : Box) (t : ℕ) (x : Site (sides (t+t+2) R))
    (h : x 0 = pinMid t t) :
    ribbonHeight (N := sides (t+t+2) R) (pinMid t t) x = 0 := by
  change cyclicGap (pinMid t t) (x 0) = _
  rw [h,cyclic_self]

theorem pin_height_last (R : Box) (t : ℕ) (x : Site (sides (t+t+2) R))
    (h : x 0 = Fin.last (t+t+1)) :
    ribbonHeight (N := sides (t+t+2) R) (pinMid t t) x = t+1 := by
  change cyclicGap (pinMid t t) (x 0) = _
  rw [h]
  simp only [pinMid,cyclicGap,Fin.val_last]
  omega

#print axioms pin_law
#print axioms pin_height_mid
#print axioms pin_height_last
end
end GapChain.Thermal
