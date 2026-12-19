namespace R2456.PolarizedFlags

theorem determinant (a b c x y : Int) :
  a*x^2 + b*y^2 + c*(x+y)^2 = (a+c)*x^2+2*c*x*y+(b+c)*y^2 ∧
  (a+c)*(b+c)-c*c = a*b+a*c+b*c := by grind
#print axioms determinant

theorem nonzero (a b c : Int) (ha : a = 1 ∨ a = -1)
   (hb : b = 1 ∨ b = -1) (hc : c = 1 ∨ c = -1) :
   let d := (a+c)*(b+c)-c*c
   (d=3 ∨ d = -1) ∧ d ≠ 0 := by grind
#print axioms nonzero

theorem flags (s : Int) (hs : 4 ≤ s) :
   0 < s-3 ∧ 0 < s-1 ∧
   (s+1)+2=s+3 ∧ s-3+2=s-1 ∧
   s+1 < s+3 ∧ s-1 < s+1 ∧ (s-1)+2=s+1 ∧
   (s+5)-3=s+2 ∧ s+3-2=s+1 ∧ s+3-1=s+2 := by omega
#print axioms flags

theorem degree (s : Int) (hs : 3 ≤ s) :
   0 < s-1 ∧ (s-1)+2=s+1 ∧
   (s+5)-3=s+2 ∧ s+3-2=s+1 ∧ s+3-1=s+2 ∧
   s+3-4=s-1 ∧ s+1-2=s-1 ∧
   s+5-4=s+1 ∧ s+4-2=s+2 := by omega
#print axioms degree

theorem des (n m : Nat) (hm : m < n) (h : 2 ≤ m) :
   m-1 < n-1 ∧ m+(n-m)=n ∧ 0<n-m := by omega
#print axioms des

theorem shift (v b d e : Int) :
   v-(b+d+e) = -b+(v-d)-e ∧ v-(-b+d+e)=b+(v-d)-e := by grind
#print axioms shift
end R2456.PolarizedFlags
