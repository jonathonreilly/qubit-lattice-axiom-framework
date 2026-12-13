namespace R2456

theorem tiltRadii :
    3 * 10 < 100 ∧ 20 + 10 < 100 ∧ 2 * 4 < 100 ∧
    4 * 16 = 64 ∧ 3 < 2^6 * 2^14 ∧ 4 < 100 := by decide
#print axioms tiltRadii

theorem tiltBounds :
    2 * 2 < 6 ∧ 4 < 10 ∧ 8 < 10 ∧ 10 < 12 ∧ 12 < 13 ∧
    3 * 12 > 10 ∧ 4 * 12 > 10 ∧ 2^4 = 16 ∧ 2 * 16 = 32 := by decide
#print axioms tiltBounds

theorem tiltCells (r : Nat) (h : 1 ≤ r) :
    2 * (r+1) ≤ 4*r ∧ 4*r - (r-1) ≥ 3*r ∧ 4*r+(r-1) ≤ 5*r ∧
    5*r + 4*r ≤ 32*r ∧ 2*(5*r) = 10*r := by
  omega
#print axioms tiltCells

theorem tiltReach (r j : Nat) (h : 13*(r+j) ≤ r*14) :
    12*(r+j) ≤ 13*r := by
  omega
#print axioms tiltReach

theorem tiltWeights (h i j : Int) :
    (h+i)*4 - 4*h = 4*i ∧ (h+i)*4 - 4*(h+j) = 4*(i-j) ∧
    -6*h+2*h+h ≤ -3*h ∧ 8*h - 10*h = -2*h := by
  omega
#print axioms tiltWeights

end R2456
