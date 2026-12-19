namespace R2456.ChargeSymbol

theorem scalarKernel (k : Int) :
    -(-2*k) = 2*k ∧ -(8*k) = 2*k*(-4) ∧ 4*2= (8:Int) ∧ 2*2 = (4:Int) := by grind
#print axioms scalarKernel

theorem euclideanPair (a b c d i j k l w : Int) :
   let h := 2*(a*b-c*d)
   let g := -8*(a*i*b*j-c*i*d*j-a*k*b*l+c*k*d*l)
   (w*a*c-2*i*k)*(w*b*d-2*j*l) - (w*a*d-2*i*l)*(w*b*c-2*j*k) =
   w*(w*a*c*b*d-w*a*d*b*c-2*a*c*j*l-2*b*d*i*k+2*a*d*j*k+2*b*c*i*l)
   := by grind
#print axioms euclideanPair

theorem exponent (s : Int) :
   (s+1)+(s-3) = 2*(s-1) ∧ (s+1)-(s-3) = 4 ∧
   (s+1)+2=(s+2)+1 ∧ s-3+2=(s+2)-3 ∧ s+2-4=s-2 := by grind
#print axioms exponent

theorem residual (x p a b c : Int) :
  (x-p)^2 = x^2-2*x*p+p^2 ∧
  (-2*p)*(-a) = 2*p*a ∧
  a*(b*c)-b*(a*c)=0 ∧ 2*x*p + (x*x-2*p*x) = x*x := by grind
#print axioms residual

theorem commutator (s p q t : Int) :
   (-s*p*p)*q - q*(s*p*p) = -2*s*p*p*q ∧
   (s*p*p)*q-q*(s*p*p)=0 ∧
   p^2+q^2-(p+q)^2 = -2*p*q ∧ 2+(-1)+(-1) = (0:Int) := by grind
#print axioms commutator

theorem spinCount (s : Int) :
  2*(s+3) - ((s+1)+(s-3))=8 ∧
  2*(s+2)-((s+2)+(s-2))=4 ∧
  2*(s+3)-2*(s-1)=8 ∧
  2*(s+2)-2*s=4 := by grind
#print axioms spinCount
end R2456.ChargeSymbol
