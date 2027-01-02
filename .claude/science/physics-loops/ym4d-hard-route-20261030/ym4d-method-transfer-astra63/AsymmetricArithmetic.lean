namespace R2456

theorem asymmetricInverse :
    3*4 = 12 ∧ 2*3-4=2 ∧ 2*3 ≤ 3*2 ∧
    2*3=6 ∧ 7*4=28 ∧ 4*4=16 ∧ 1+6=7 := by decide
#print axioms asymmetricInverse

theorem asymmetricProduct (i : Nat) : 2^(i+1)=2^i*2 := by
  exact Nat.pow_succ 2 i
#print axioms asymmetricProduct

theorem squareTail (p m j : Int) (h : p+2*m+1 ≤ j) (h0 : 0 ≤ j) :
    -j^2+p*j+2*m*j ≤ -j := by
  have k := Int.mul_nonneg (show 0 ≤ j-(p+2*m+1) by omega) h0
  grind
#print axioms squareTail

theorem squareSums (j : Int) :
    2*(j^2+2*j+3)-((j+1)^2+2*(j+1)+3)=j^2 := by grind
#print axioms squareSums

end R2456
