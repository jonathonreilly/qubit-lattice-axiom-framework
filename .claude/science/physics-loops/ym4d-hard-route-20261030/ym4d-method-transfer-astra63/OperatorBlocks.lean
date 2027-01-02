namespace R2456.OperatorBlocks
theorem oscillator (a b d : Int) (h : a-b=2) (j : 2*d=2+a+b) :
    a=d ∧ b=d-2 ∧ -(a+2)-(-(b+2))= -2 ∧
    2 + (-(a+2)) + (-(b+2)) = -2*d := by omega
#print axioms oscillator
theorem evaluations (d : Int) (h : d≥2) :
    (d+1-1)=d ∧ (d-1-1)=d-2 ∧
    -(-d+1)-1=d-2 ∧ -(-d-1)-1=d ∧ d+1>0 ∧ d-1>0 := by omega
#print axioms evaluations
theorem dimensions (x : Int) :
    (x+1)*(x-1)=x*x-1 ∧ (x+1)^2 - x^2=2*x+1 ∧
    x*(x+2)-(x-2)*x=4*x ∧ (x+1)^2-1=x*(x+2) ∧
    (x-1)^2-1=x*(x-2) := by grind
#print axioms dimensions
theorem minimumSize (x : Nat) (h : x≥2) :
    x+1≥3 ∧ x-1≥1 := by omega
#print axioms minimumSize
theorem tracePair (m i : Int) :
    ((m+1)-i)*((m+1)+i)=(m+1)^2-i^2 ∧
    ((m+1)-i)+((m+1)+i)=2*(m+1) := by grind
#print axioms tracePair
theorem traceSubset (m j a : Int) :
    (m+a+1)-(j+a+1)=m-j ∧ (j+a+1)-1=j+a := by omega
#print axioms traceSubset
theorem rankTest (a b c x y : Int) (ha : a>0) (hc : c>x) :
    a+c-1>x ∧ (1+y)-(1+y)=0 ∧ (1+y)-(0+y)=1 ∧
    2*a*c=a*(2*c) := by constructor; omega; grind
#print axioms rankTest
theorem split (t d x y : Int) :
    d*(x-y)+t*y = d*x-(d-t)*y ∧ d*x-(d-t)*y - d*(x-y)=t*y := by grind
#print axioms split
theorem crossing (d e : Int) (hd : d≤ -2) (he : e≥2) :
    (-d-2)+e=e-d-2 ∧ (-d-2)+e<e-d ∧
    (e-2)+(-d)<e-d ∧ e-2<e ∧ -d-2< -d := by omega
#print axioms crossing
theorem sameSign (e d : Int) :
    (e-2)-(d-2)=e-d ∧ (-e)-(-d)=d-e ∧
    (-e-2)-(-d-2)=d-e ∧ -d-(-e)=e-d := by omega
#print axioms sameSign
theorem degreeTest (a b t : Int) (ha : a≥0) (hb : b≥0) :
    2*a+t≥t ∧ 2*b+t≥t ∧ (2*a+t=t → a=0) ∧ (2*b+t=t → b=0) := by omega
#print axioms degreeTest
theorem window (b m n : Int) (h : n≤b*m) (hm : m≥2) :
    n+4*m≤b*m+6*m ∧ b*m+6*m+2*m=b*m+8*m := by omega
#print axioms window
theorem diagonal (n t : Int) (hn : n≥3) (ht : -2 ≤ n*t) (ht' : n*t ≤ 2) :
    t=0 := by
  by_cases h : t≥1
  · have hp : n*1 ≤ n*t := Int.mul_le_mul_of_nonneg_left h (by omega)
    omega
  by_cases g : t≤ -1
  · have hp : n*t ≤ n*(-1) := Int.mul_le_mul_of_nonneg_left g (by omega)
    omega
  omega
#print axioms diagonal
theorem bracketPower (k m n : Int) :
   (k-1)+(m-1)-(n-1)=k+m-n-1 ∧
   k+m-(k+m-1)-1=0 ∧ (2:Int)+2-2-1=1 := by omega
#print axioms bracketPower
theorem harmonic (s : Int) :
    (4+2+2)*(-1)*s=2*(-4)*s ∧ 2*(-2)*s= -4*s ∧
    (4+2+2)*(-1)=(-8:Int) := by grind
#print axioms harmonic
end R2456.OperatorBlocks
