namespace R2456.ChargeRelations
theorem inputs (d j l m b : Int) :
  let t := d-3-l
  3+l-d-j+(j+t+1)=1 ∧
  4+l-(d+1)-j+(j+t+1)=1 ∧
  3+l-d+m-(m-t+1)= -1 ∧
  4+l-(d+1)+m-(m-t+1)= -1 ∧
  (d+b)-3-(l+b)=t ∧ 3+t+l=d := by grind
#print axioms inputs
theorem shifts (j k l r a : Int) :
  j+k+l-k=j+l ∧
  (l+3+r)+k+a=3+(k+l)+(r+a) ∧
  (3+k+l)-3=k+l ∧ k+l-1+1=k+l ∧ 1+k+l-(k+l-1)=2 ∧
  k+l-1+2=k+l+1 ∧ k+l-1-2=k+l-3 := by grind
#print axioms shifts
theorem currentDiv (a b c d p t v : Int) :
  (a-b)-(c-d) = a-c-b+d ∧
  (p+t+3)*v-4*v+v=(p+t)*v := by grind
#print axioms currentDiv
theorem eulerBracket (p q m a b c d e f : Int) :
   m*b*(m+q)*a - m*d*(m+p)*c =
       m*((q+m)*a*b-(p+m)*c*d) ∧
   (q+1)*e-(p+1)*e=(q-p)*e ∧
   (q+m)-(1+m)-(q-1)=0 ∧
   (q+m)*1 - (1+m)*f -(q-1)*1=(1+m)*(1-f) := by grind
#print axioms eulerBracket
theorem weights (k l m : Nat) (hk : 1 ≤ k) (hl : 1 ≤ l) (hm : 1 ≤ m) :
    1 ≤ k+l-1 ∧ 1 < m+1 ∧ k+l-1+2 > k+l ∧
    k+l-1+1=k+l ∧ 1 ≤ m+1 := by omega
#print axioms weights
theorem constants (j d t m l : Int) (hl : l ≥ 0) (hm : m < t) (h : d = 3 + t + l) :
  3+l-d+m ≤ -1 ∧ 4+l-(d+1)+m ≤ -1 := by omega
#print axioms constants
end R2456.ChargeRelations
