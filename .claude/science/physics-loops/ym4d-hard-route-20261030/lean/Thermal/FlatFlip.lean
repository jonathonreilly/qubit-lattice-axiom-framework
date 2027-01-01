import Thermal.ElectricRows
import Thermal.Alternating

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

def dark (R : Box) : Slice R := fun _ => centerMinus

theorem center_twice (i : Edge R) (x : Slice R) :
    turn i (dark R) (turn i (dark R) x) = x := by
  funext j
  by_cases h : j = i
  · subst j
    simp only [turn,Pi.mul_apply,Pi.inv_apply,rotateLink,if_true,dark,flip_inv]
    exact (show centerMinus * (centerMinus * x i) = x i by
      simpa only [flip_inv] using inv_mul_cancel_left centerMinus (x i))
  rw [turn_other _ _ _ h,turn_other _ _ _ h]

theorem step_distinct (hv : R.Valid) (x : Vertex R) (i : Fin 3) :
    spatialStep x i ≠ x := by
  have hn : 2 ≤ spatialSides R i := by
    obtain ⟨hx,hy,hz⟩ := hv
    fin_cases i <;> simp [spatialSides] <;> omega
  intro h
  have hr : finRotate (spatialSides R i) (x i) = x i := by
    simpa [spatialStep] using congrFun h i
  let : NeZero (spatialSides R i) := ⟨by omega⟩
  rw [finRotate_apply] at hr
  have ha := congrArg Fin.val (show (1 : Fin (spatialSides R i)) = 0 from add_eq_left.mp hr)
  change 1 % spatialSides R i = 0 at ha
  rw [Nat.mod_eq_of_lt hn] at ha
  contradiction

#print axioms center_twice
#print axioms step_distinct
end
end GapChain.Thermal
