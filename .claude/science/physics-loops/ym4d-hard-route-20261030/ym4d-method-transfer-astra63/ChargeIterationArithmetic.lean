namespace R2456

theorem chargeWeights :
   3+1=4 ∧ 4-1=3 ∧ 3+2=5 ∧ 3 ≤ 4 ∧
   (2:Int)*1+0=2 ∧ 4*2=8 ∧ 1*16 < 32 := by decide
#print axioms chargeWeights

theorem chargeAnnulus :
    8-3>3 ∧ 1*8>2*2 ∧ 2+2 < 4*2 ∧ 1*8<16 ∧ 8*8>16 := by decide
#print axioms chargeAnnulus

theorem chargeBands (q p j : Int) (hj : 0 ≤ j) (hq : 2*p+2 ≤ q) :
   2*p*(j+2)-q*(j+1) ≤ 4*p-q-2*j := by
  have k : 0 ≤ (q - (2*p+2))*j := Int.mul_nonneg (by omega) hj
  grind
#print axioms chargeBands

theorem chargePower (n : Nat) : n+1 ≤ 2^n := by
  induction n with
  | zero => decide
  | succ n ih =>
      rw [Nat.pow_succ]
      omega
#print axioms chargePower

theorem chargeSteps (n d m : Nat) (hm : 4*d ≤ m) :
    m + 4*d*n ≤ m*2^n := by
  have a := Nat.mul_le_mul_left m (chargePower n)
  have b := Nat.mul_le_mul_right n hm
  rw [Nat.mul_add,Nat.mul_one] at a
  omega
#print axioms chargeSteps

theorem chargeSums (n d : Int) :
    (n+(n+2))*d = 2*d+2*d*n ∧
    2*d*n + 1 - 4*d*n - (2*d+1) = -2*d*(n+1) ∧
    n+2-(n+1)=1 := by grind
#print axioms chargeSums

end R2456
