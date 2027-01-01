import Thermal.FaceRows

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

attribute [local fun_prop] continuous_halfTrace

def electricLog (β : ℝ) (R : Box) : C(Slice R × Slice R,ℝ) :=
  ⟨fun z => -β * temporalAction z, by
    unfold temporalAction
    fun_prop⟩

def horizontal (F : C(Slice R × Slice R,ℝ)) (c : Edge R → Edge R → ℝ) :=
  ∀ i j, i ≠ j → ∀ g l x w,
    F (x,turn i g (turn j l w)) - F (x,turn j l w) -
      (F (x,turn i g w) - F (x,w)) ≤ 4*c i j

def through (F : C(Slice R × Slice R,ℝ)) (r : ℝ) :=
  ∀ i g x u w, F (x,turn i g w) - F (x,w) - (F (u,turn i g w) - F (u,w)) ≤ 4*r

def rowControl (F : C(Slice R × Slice R,ℝ)) (a r : ℝ) :=
  through F r ∧ ∃ c, (∀ i j, 0 ≤ c i j) ∧ (∀ i, ∑ j, c i j ≤ a) ∧ horizontal F c

theorem time_diff (β : ℝ) (i : Edge R) (g x y : Slice R) :
    electricLog β R (x,turn i g y) - electricLog β R (x,y) =
      -β * ((1 - halfTrace (turn i g y i * (x i)⁻¹)) - (1 - halfTrace (y i * (x i)⁻¹))) := by
  simp only [electricLog,ContinuousMap.coe_mk,temporalAction,← mul_sub,← Finset.sum_sub_distrib]
  congr 1
  exact Finset.sum_eq_single_of_mem i (Finset.mem_univ _) (fun j _ h => by rw [turn_other _ _ _ h,sub_self])

theorem time_diff_first (β : ℝ) (i : Edge R) (g x y : Slice R) :
    electricLog β R (turn i g x,y) - electricLog β R (x,y) =
      -β * ((1 - halfTrace (y i * (turn i g x i)⁻¹)) - (1 - halfTrace (y i * (x i)⁻¹))) := by
  simp only [electricLog,ContinuousMap.coe_mk,temporalAction,← mul_sub,← Finset.sum_sub_distrib]
  congr 1
  exact Finset.sum_eq_single_of_mem i (Finset.mem_univ _) (fun j _ h => by rw [turn_other _ _ _ h,sub_self])

theorem electric_horiz (β : ℝ) (R : Box) :
    horizontal (electricLog β R) (fun _ _ => 0) := by
  intro i j h g l x w
  rw [time_diff,time_diff,turn_pair _ _ h,turn_other _ _ _ h,turn_other _ _ _ h]
  simp

theorem electric_first (β : ℝ) (i j : Edge R) (h : i ≠ j) (g l w y : Slice R) :
    electricLog β R (turn i g (turn j l w),y) - electricLog β R (turn j l w,y) -
      (electricLog β R (turn i g w,y) - electricLog β R (w,y)) = 0 := by
  rw [time_diff_first,time_diff_first,turn_pair _ _ h,turn_other _ _ _ h,turn_other _ _ _ h,sub_self]

theorem electric_through {β : ℝ} (hb : 0 ≤ β) (R : Box) :
    through (electricLog β R) β := by
  intro i g x u w
  rw [time_diff,time_diff]
  linarith only [mul_le_mul_of_nonneg_left
      (trace_move (w i * (x i)⁻¹) (turn i g w i * (x i)⁻¹)) hb,
    mul_le_mul_of_nonneg_left (trace_move (turn i g w i * (u i)⁻¹) (w i * (u i)⁻¹)) hb]

theorem electric_two {β : ℝ} (hb : 0 ≤ β) (i j : Edge R) (g l w y : Slice R) :
    electricLog β R (turn i g w,turn j l y) - electricLog β R (turn i g w,y) -
      (electricLog β R (w,turn j l y) - electricLog β R (w,y)) ≤
      4 * (if i = j then β else 0) := by
  by_cases h : i = j
  · rw [if_pos h]
    exact electric_through hb R j l _ _ _
  rw [if_neg h,time_diff,time_diff,turn_other _ _ _ (Ne.symm h)]
  simp

#print axioms time_diff
#print axioms time_diff_first
#print axioms electric_horiz
#print axioms electric_first
#print axioms electric_through
#print axioms electric_two
end
end GapChain.Thermal
