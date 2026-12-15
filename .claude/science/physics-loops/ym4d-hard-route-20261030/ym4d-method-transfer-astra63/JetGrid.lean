namespace R2456.JetGrid
theorem powers (j d k l a f m P : Nat) (ha : a ≤ m) (hf : f ≤ m) (hl : a ≤ l)
     (hk : l ≤ k) (hd : 2 ≤ d) :
   j+1+1=j+2 ∧ d-2+1=d-1 ∧ d < 2*(d+1) ∧
   f ≤ (m-a)+l ∧ P*l ≤ P*k := by
    have hh := Nat.mul_le_mul_left P hk
    omega
#print axioms powers
theorem euler (j n a b c : Int) :
   4+(j-2)=j+2 ∧ n+1+1=n+2 ∧
   (a-1)+(b-1)+1=a+b-1 ∧ (a-1)+(b-1)+(c-1)+2=a+b+c-1 := by grind
#print axioms euler
theorem small (j : Nat) : 0 < j+2 ∧ 0 < j+1 := by omega
#print axioms small
theorem transverse (p q r s a b c d : Int) :
  let h := p*p+q*q+r*r+s*s
  let w := p*a+q*b+r*c+s*d
  p*(h*a-p*w)+q*(h*b-q*w)+r*(h*c-r*w)+s*(h*d-s*w)=0 := by grind
#print axioms transverse
end R2456.JetGrid
