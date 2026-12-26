namespace R2456

theorem curlContactNumerator (j : Nat) :
    2 + 2 + 2*j = 4 + 2*j := rfl
#print axioms curlContactNumerator

theorem affineEdgeCoefficient : (2 : Int) * (-2) = -4 ∧ (2 : Int) * (-1) * 2 = -4 := by decide
#print axioms affineEdgeCoefficient

theorem rankTwoInsertion : 2 * 2 = 4 ∧ 4 * 2 = 8 ∧ 3 * 2 = 6 ∧ 2 * 6 = 12 := by decide
#print axioms rankTwoInsertion

theorem diagonalProjection : (3 : Int)*(-1)*2 + 3*1*(-2) = -12 ∧ (3:Int)*(-2) = -6 := by decide
#print axioms diagonalProjection

theorem mixedDivergence : (3:Int)*(-2)*(-4) = 8*3 ∧ (4:Int)*5-8=12 ∧ (5:Int)-8 = -3 := by decide
#print axioms mixedDivergence

end R2456
