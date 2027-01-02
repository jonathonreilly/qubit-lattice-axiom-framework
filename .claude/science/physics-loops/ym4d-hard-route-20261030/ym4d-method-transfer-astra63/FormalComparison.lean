namespace R2456.FormalComparison
theorem sample (i j L B H h : Int) (hb : B ≥ 0) (hj : j ≤ i)
    (ha : B > 2 * (h+1+L)) (hc : 2*H+1-2*B*i>2*(h+1)) :
    2*H+1-2*B*j>2*(h+1) ∧ (2*i+1-2*j)*B-2*L>2*(h+1) := by
  have e := Int.mul_le_mul_of_nonneg_left hj hb
  grind
#print axioms sample
theorem shell (k t j d l : Int) :
    k+3+d-(3+t+d)-j=k-j-t ∧ l+j-(j+t+l)= -t ∧
    j-1+5-4-j=0 ∧ j+2+3-5-j=0 := by omega
#print axioms shell
theorem parity (b i : Nat) (odd : (b+i)%2=1) :
    (b%2=0 ∧ i%2=1) ∨ (b%2=1 ∧ i%2=0) := by omega
#print axioms parity
theorem betaIndices : 192*2/4^2=24 ∧ 24*2=48 ∧ 4^2=16 := by decide +kernel
#print axioms betaIndices
theorem betaSign (u x y : Int) (h : y=x+u) :
    y^2-x^2=2*x*u+u^2 := by grind
#print axioms betaSign
theorem wick (j n m l t : Int) (ht : t≥0) (hn : n≥0) (hm : m≥0) (hl : l≥0) :
   (j+6+t>j+2) ∧ (j-6-n-m-l<j+2) ∧
   (j-2-n+4+t=j+2 ↔ t=n) ∧
   (j-2-n-2-m+2+t=j+2 ↔ t=n+m+4) ∧
   n+m+4=(n+2)+(m+2) ∧ n<n+2 := by omega
#print axioms wick
theorem matched (N inner cross outer : Nat) (h : N=inner+inner+cross)
    (h' : N=outer+outer+cross) (hzero : inner=0) :
    outer=0 ∧ cross=N := by omega
#print axioms matched
end R2456.FormalComparison
