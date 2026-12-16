namespace R2456.SignalRank

theorem phases : (8:Nat)*2=16 ∧ 8-5=3 ∧ 8-3=5 ∧ 5-3=2 ∧
  8-2=6 ∧ 2*4=8 ∧ 4*4=16 ∧ 2*8=16 ∧ 16-1=15 ∧ 3+1=4 ∧
  8*4=32 ∧ 2*3=6 ∧ 2*5=10 ∧ 16-10=6 ∧ 6-4=2 ∧
  2+2=4 ∧ 4+1=5 ∧ 2*2*2=8 ∧ 4*2=8 ∧ 2*1=2 := by decide +kernel
#print axioms phases

theorem centers (l x : Int) (h : l>0) :
   (x - 3*l ≥ l ∨ x - 3*l ≤ -l) ∨
   (x - 5*l ≥ l ∨ x - 5*l ≤ -l) := by omega
#print axioms centers

theorem lower (n q : Int) (h : n≥1) :
     (n-1)*q+q=n*q := by rw [Int.sub_mul,Int.one_mul]; omega
#print axioms lower

theorem shrink (n k : Int) :
   2*(n+k)-k=2*n+k ∧ 2*n+k-n=n+k ∧
   2*n+2*k-2*n=2*k := by omega
#print axioms shrink

theorem bound (n m : Int) (h : m≥3) (k : n≥0) :
    -(m-1)*n≤ -2*n := by
   rw [Int.neg_mul, Int.neg_mul]
   exact Int.neg_le_neg (Int.mul_le_mul_of_nonneg_right (by omega) k)
#print axioms bound

theorem norm : (4:Nat)*2=8 ∧ 1+2=3 ∧ 2*2+1=5 ∧ 5-1=4 ∧ 3+2=5 ∧
    4*4=16 ∧ 2*4=8 ∧ 6+2+2=10 ∧ 4+0=4 ∧
    62*1=62 ∧ 12*1=12 ∧ 2*6=12 := by decide +kernel
#print axioms norm

end R2456.SignalRank
