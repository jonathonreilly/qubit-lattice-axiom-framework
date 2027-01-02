namespace R2456.AxisShift

def phi (x : Rat) : Rat := 1 - (1-x)^2/(2*x^2)
def step (x r : Rat) : Rat := (max x r)^2 * phi x

def pass (q a b c : Rat) : Prop :=
  let x := step q a
  let y := step x b
  let z := step y c
  1/2 ≤ q ∧ q ≤ 1 ∧ 1/2 < x ∧ x ≤ 1 ∧ 1/2 < y ∧ y ≤ 1 ∧
  1/2 < z ∧ z ≤ 1 ∧ 9381/10000 < phi z
instance (q a b c : Rat) : Decidable (pass q a b c) := by
  unfold pass
  infer_instance

set_option maxHeartbeats 8000000

theorem logCap : (9381 : Rat)/10000*(1+64/1000+(64/1000)^2/2+(64/1000)^3/6) > 1 :=
  by decide +kernel
#print axioms logCap

theorem Shift1_800 : pass (800/1000) (981/1000) 0 0 := by decide +kernel
#print axioms Shift1_800

theorem Shift1_850 : pass (850/1000) (973/1000) 0 0 := by decide +kernel
#print axioms Shift1_850

theorem Shift1_900 : pass (900/1000) (969/1000) 0 0 := by decide +kernel
#print axioms Shift1_900

theorem Shift2_600 : pass (600/1000) (966/1000) (966/1000) 0 := by decide +kernel
#print axioms Shift2_600

theorem Shift2_650 : pass (650/1000) (951/1000) (951/1000) 0 := by decide +kernel
#print axioms Shift2_650

theorem Shift2_700 : pass (700/1000) (944/1000) (944/1000) 0 := by decide +kernel
#print axioms Shift2_700

theorem Shift2_750 : pass (750/1000) (940/1000) (940/1000) 0 := by decide +kernel
#print axioms Shift2_750

theorem Shift2_800 : pass (800/1000) (938/1000) (938/1000) 0 := by decide +kernel
#print axioms Shift2_800

theorem Shift2_900 : pass (900/1000) (936/1000) (936/1000) 0 := by decide +kernel
#print axioms Shift2_900

theorem Shift3_520 : pass (520/1000) (971/1000) (971/1000) (971/1000) := by decide +kernel
#print axioms Shift3_520

theorem Shift3_550 : pass (550/1000) (935/1000) (935/1000) (935/1000) := by decide +kernel
#print axioms Shift3_550

theorem Shift3_600 : pass (600/1000) (907/1000) (907/1000) (907/1000) := by decide +kernel
#print axioms Shift3_600

theorem Shift3_625 : pass (625/1000) (900/1000) (900/1000) (900/1000) := by decide +kernel
#print axioms Shift3_625

theorem Shift3_650 : pass (650/1000) (896/1000) (896/1000) (896/1000) := by decide +kernel
#print axioms Shift3_650

theorem Shift3_700 : pass (700/1000) (891/1000) (891/1000) (891/1000) := by decide +kernel
#print axioms Shift3_700

theorem Shift3_750 : pass (750/1000) (888/1000) (888/1000) (888/1000) := by decide +kernel
#print axioms Shift3_750

end R2456.AxisShift
