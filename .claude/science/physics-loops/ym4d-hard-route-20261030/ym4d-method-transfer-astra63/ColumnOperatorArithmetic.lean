namespace R2456
theorem interpolationRadii :
    (8:Nat)>1+3 ∧ 8-1-3=4 ∧ 3-1=2 ∧ 2*(1:Nat)=2 := by decide
#print axioms interpolationRadii
theorem cardinalBound (j : Nat) (hj : 1 ≤ j) : 2*j ≤ 2*(2*j-1) := by omega
#print axioms cardinalBound
theorem blockMargins (m d i : Nat) (hm : m < i) (hd : i ≤ d) :
    16*d+1>16*(m+1) ∧ 16*i≥16*(m+1) := by omega
#print axioms blockMargins
end R2456
