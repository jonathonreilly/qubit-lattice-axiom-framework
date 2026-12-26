namespace R2456.FourthHarmonic

theorem orders (j k : Int) (a : -2 ≤ j) (b : -2 ≤ k) :
    (4+j+k=0 → j= -2 ∧ k= -2) ∧
    (0 ≤ j → 2+j+k=0 → j=0 ∧ k= -2) := by omega
#print axioms orders

theorem squares (D x y : Int) :
   (D+x+y)^2=D^2+2*D*x+2*D*y+x^2+2*x*y+y^2 ∧
   (D-x-y)^2=D^2-2*D*x-2*D*y+x^2+2*x*y+y^2 := by grind
#print axioms squares

theorem frame (s p q x y z : Int) :
    (s+p*q)*x-q*(p*x+q*y)-q*z = s*x-q*z-q^2*y ∧
    (s+p*q)-2*p*q = s-p*q := by grind
#print axioms frame

theorem angularDerivative (u v w : Int) :
    w+4*v+2*(v+4*u)=w+6*v+8*u ∧ 4*(u+2*v)-8*v=4*u := by grind
#print axioms angularDerivative

theorem exponents : (1:Int)-1+2*2+1=5 ∧
   (-5:Int)-2= -7 ∧ (-4:Int)+4=0 ∧ (6:Int)-4=2 ∧
   (2:Int)*4=8 ∧ 8-4=4 ∧ 2*8=16 ∧ 8*2=16 ∧
   (4:Int)*2=8 ∧ 7+1=8 ∧ (2:Int)^2=4 ∧ (2:Int)^4=16 := by decide
#print axioms exponents

theorem bessel (k : Nat) :
    2*(k+1)+2 = 2*k+4 ∧ 4+2=6 ∧
    (2:Nat)*1=2 ∧ (3:Nat)*2*1=6 := by
  exact ⟨by omega, by decide, by decide, by decide⟩
#print axioms bessel

end R2456.FourthHarmonic
