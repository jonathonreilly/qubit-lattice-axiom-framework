namespace R2456

theorem circularProjection (q : Int) :
   (1 - 2*q + q*q) = (1-q)*(1-q) := by
  simp only [Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_one]
  omega
#print axioms circularProjection

theorem nullProjection (d x t : Int) :
    2*(d*d*x)+(d*(d*x-t))=d*(3*d*x-t) := by
  simp only [Int.mul_sub, Int.mul_assoc]
  rw [Int.mul_left_comm d 3 (d*x)]
  omega
#print axioms nullProjection

theorem improvementCancellation (d x : Int) :
    3*d*x - 3*(d*x)=0 := by
  rw [Int.mul_assoc, Int.sub_self]
#print axioms improvementCancellation

theorem comparisonExponents (n m : Nat) (hn : 10 ≤ n) (hm : 2*n+20 < m) :
    7 < 2*n ∧ 8 < 2*m-1 ∧ 6+n+1 < m ∧ n+2 < m ∧ n ≤ 2*n ∧ 2*n ≤ 2*m := by
  omega
#print axioms comparisonExponents

theorem rayExponents (r : Nat) (hr : 4 ≤ r) :
    2*(r-2) > 3 ∧ (3+r)-2+1=2+r ∧ 3+r-1=2+r ∧
    2*(2+r)-2*r=4 ∧ 4-1>2 := by omega
#print axioms rayExponents

theorem angularRigidity (a b c d e f : Int)
   (px : a + 2*b + d = 0) (nx : a - 2*b + d = 0)
   (py : a + 2*c + f = 0) (ny : a - 2*c + f = 0)
   (oblique : 25*a + 30*b + 40*c + 9*d + 24*e + 16*f = 0) :
   b=0 ∧ c=0 ∧ d= -a ∧ f= -a ∧ e=0 := by omega
#print axioms angularRigidity

theorem tripleExponents (r : Nat) :
   3 + r + r + r = 3 + 3*r ∧ (3+3*r) + 2*3 = 9 + 3*r ∧
   3 + 3*3 = 12 ∧ 4 + 3*3 = 13 := by omega
#print axioms tripleExponents

end R2456
