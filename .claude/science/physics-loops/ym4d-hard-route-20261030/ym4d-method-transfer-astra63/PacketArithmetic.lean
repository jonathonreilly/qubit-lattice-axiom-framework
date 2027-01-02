namespace R2456

theorem cutLoss (m d : Int) (h : m ≤ d) :
    (d+1)-m = (d-m)+1 ∧ (d+1)-m ≥ 1 := by omega
#print axioms cutLoss

theorem spectralGrade (i m j : Int) (h : i ≤ m) (k : m < j) :
    i-j ≤ -1 := by omega
#print axioms spectralGrade

theorem taylorTail (j m l : Nat) (h : j ≤ m) (k : m-j < l) :
    j+l ≥ m+1 ∧ j+(m-j+1) = m+1 := by omega
#print axioms taylorTail

theorem surfaceWeights : (4:Nat)-3=1 ∧ (3:Nat)+1=4 := by decide
#print axioms surfaceWeights

end R2456
