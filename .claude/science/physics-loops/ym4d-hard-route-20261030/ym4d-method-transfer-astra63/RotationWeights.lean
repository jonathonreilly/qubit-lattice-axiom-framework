namespace R2456.RotationWeights

theorem modulation :
    (2:Nat)*4=8 ∧ 1*8 ≤ (4-1)*8 ∧ 1*8 ≤ 4*2 ∧
    (1:Int)*8 - 4*2 = 0 ∧ (4-1:Int)*8 ≥ 4 := by decide
#print axioms modulation

theorem separation :
    (99:Nat)*10*20 ≥ 9*21*100 ∧
    2 * 99 > 100 ∧ 3 * 99 > 2 * 100 ∧
    (9:Int)*2 > 10 ∧ (9:Int)*2 - 10 ≥ 5 := by decide
#print axioms separation

theorem shellCosts :
    (-3:Int)+1+3=1 ∧ (-2:Int)+2+1-3= -2 ∧
    (1:Int)+1=2 ∧ (-3:Int)+0= -3 ∧
    (2:Int)-4= -2 ∧ (-2:Int)+1= -1 := by decide
#print axioms shellCosts

theorem nullRotation :
    (1:Int) + 1 = 2 ∧ (1:Int)-1=0 ∧
    (-1:Int)*1*1 = -1 ∧ (-1:Int)*(-1)*1 = 1 ∧
    (-1:Int)*(-1)=1 ∧ (2:Int)*1=2 := by decide
#print axioms nullRotation

end R2456.RotationWeights
