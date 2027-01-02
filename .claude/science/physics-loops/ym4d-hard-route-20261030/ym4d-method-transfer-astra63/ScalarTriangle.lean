namespace R2456.ScalarTriangle

theorem medianCounts (m : Nat) :
    2*(m+1) = 2*m+2 ∧ (m+1)+(m+1) = 2*m+2 ∧
    (2*(m+1)+1)-2+1 = 2*m+2 ∧ (2*(m+1))-2+1 = 2*m+1 := by
  omega
#print axioms medianCounts

theorem clearedWeights (i j m : Nat) :
    (m+1)+4*i+4*j = m+1+4*(i+j) ∧ 4*j + m+1 = (m+1)+j*4 := by
  omega
#print axioms clearedWeights

theorem projectionWeights :
    (3:Int) + (-1) = 2 ∧ (-1:Int)+(-1) = -2 ∧
    2 * 2 = 4 ∧ 2 * 2 * 2 = 8 ∧ 4 * 4 = 16 := by decide
#print axioms projectionWeights

theorem motionWeights :
    (2:Int)*4 - 8 = 0 ∧ (4:Int)*(-2) = -8 ∧
    8 - 4 = 4 ∧ (2:Int)*(-2) = -4 ∧ 3 - 1 = 2 := by decide
#print axioms motionWeights

theorem radialGains :
    (4:Int) - 1 > 0 ∧ (5:Int)*4-1-4*4 = 3 ∧
    (5:Int)*4-1-(4*4-1) = 4 ∧ (4:Int)*4-1-4 = 11 ∧
    (4:Int)*(4-1)>4 ∧ (3:Int)*4=12 := by decide
#print axioms radialGains

theorem scalarLimit :
    2 + 4 * ((2:Int)*0-1) = -2 ∧ 2 + 4 * ((2:Int)*1-1) = 6 ∧
    (-2:Int) + (-2) + 6 = 2 ∧
    (2:Int)*(-1)*2 = -4 ∧ (-4:Int)-2 = -(2*3) ∧ 2*2=4 := by decide
#print axioms scalarLimit

end R2456.ScalarTriangle
