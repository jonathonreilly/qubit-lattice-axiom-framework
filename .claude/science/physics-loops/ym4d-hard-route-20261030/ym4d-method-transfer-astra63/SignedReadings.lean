namespace R2456.SignedReadings
theorem profile (x : Int) :
  4*(1+x)-(4+x)=3*x ∧ 4*(1+x) ≥ (4+x) ↔ 0 ≤ x := by omega
#print axioms profile
theorem smallScale (x : Int) (h : x≥0) (b : x≤1) :
  x*x*x≤x*x ∧ 3*x≥0 := by
  have t : x=0 ∨ x=1 := by omega
  cases t <;> grind
#print axioms smallScale
theorem exponent (a : Int) (h : 2*a>1) :
  4*a>2 ∧ 4*a-2>0 ∧ 2+2+2=6 ∧ 1+2=3 ∧ 3-6= -3 := by omega
#print axioms exponent
theorem realMargins :
   (4:Nat)-1=3 ∧ (1:Nat)+2=3 ∧ (2:Nat)+2=4 ∧ (2:Nat)*2=4 ∧
   (2:Nat)*2+2=6 ∧ (3:Int)-6= -3 ∧ (2:Int)-4= -2 ∧ 4-2=2 := by decide +kernel
#print axioms realMargins
theorem identity (s t a : Int) :
  (s+t)-t=s ∧ (1-t)-(1-a)=a-t ∧ 4*t*(s+t)-t*(s+4*t)=3*s*t := by
  constructor
  · omega
  constructor
  · omega
  grind
#print axioms identity

end R2456.SignedReadings
