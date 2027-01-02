namespace R2456

-- Shifted transverse energies, sum rule, tangent quadratic constant.
theorem transverseExpansion (p q : Int) :
 (p+q)^2+(p-q)^2 = 2*p^2+2*q^2 := by grind
#print axioms transverseExpansion
theorem energyConstants : 2*(4:Nat)=8 ∧ (4:Nat)=(2:Nat)^2 := by decide
#print axioms energyConstants
-- Fourth circle moments in units of eighths, removing the two-dimensional trace.
theorem circleTraceFree (a b c : Int) :
 ((3*a+c) - 2*(a+c) = a-c) ∧
 ((3*c+a) - 2*(a+c) = c-a) ∧
 (b+b=2*b) ∧ (3+1=4) := by omega
#print axioms circleTraceFree
-- Budget exponents in (1340)-(1342). d = delta*u, in additive units.
theorem coneExponents (d u : Int) :
  (3*d-u)+(3*u-2*d) = (d-u)+3*u ∧
  (3*d-u)+(4*u-3*d) = 3*u ∧
  (2-4+2:Int)=0 ∧ (3-4+1:Int)=0 ∧ (2-2:Int)=0 := by omega
#print axioms coneExponents
-- Contact: doubled log scales with ordinary cutoff 105/100 times log Z.
theorem contactErrors :
  (105:Int)+100-3*99 < 0 ∧ (100:Int)-2*105<0 ∧
  (2:Int)*100-3*99<0 ∧ (105:Int)+100 < 3*99 ∧
  (8:Nat) > 4 ∧ (1:Nat)+3=4 := by decide
#print axioms contactErrors
theorem sourceNormAccounting (u d l r z : Int) :
  (4*u+2*u+2*r=2*(3*u+r)) ∧
  (2*u+d+l-2*(l+u) = d-l) ∧
  (-l+r = -(l-r)) ∧
  ((2:Int)*(1-2)+2*(1+2)=4) ∧
  (2*z-4*z+3*z=z) := by omega
#print axioms sourceNormAccounting
-- Chain factors for Gamma, Gaussian relation, and wave endpoints.
theorem gammaChain (n : Int) :
  (n+1)^2 = n^2+2*n+1 ∧
  2*(2*n)^2 = 8*n^2 ∧
  4*(n+1)^2 - 4*n^2=8*n+4 := by grind
#print axioms gammaChain
theorem gammaScalars :
  (2:Nat)*2^2=8 ∧ 8=2*(2:Nat)^2 ∧ (4:Nat)=2^2 ∧
  (2:Nat)*2=4 ∧ (2:Nat)^2=4 ∧ (2:Nat) < 4 := by decide
#print axioms gammaScalars
theorem thinProduct (z e g : Int) (he : 0<e) (hg : 4*e<g) :
  (-4*z+2*z+3*z-g=z-g) ∧
  ((z+e)-(z-e)=2*e) ∧
  (z-g-(z-e)+e=2*e-g) ∧
  2*e-g<0 := by omega
#print axioms thinProduct
theorem waveBands :
  (16:Nat)-2=14 ∧ 14=7*2 ∧
  (7:Nat)*4-8=20 ∧ 20*9 ≥ 8*4*4 ∧
  (28:Nat)-8=5*4 ∧ 1+4=5 ∧ (8:Nat)>1+2+1 ∧
  (3:Nat)*4=12 ∧ 4*1=4 ∧ (4:Nat)*2^2=16 := by decide
#print axioms waveBands
theorem waveMargins (p n : Nat) :
    2*p - 3*(2*p+1) = 0 ∧
    2*p*n + 2*(2*p+1)*n+n = 3*(2*p+1)*n ∧
    2*((2*p+1)*(n+1)) = 2*(2*p+1)*n + 2*(2*p+1) := by grind
#print axioms waveMargins
theorem waveRecursion :
  (4:Nat)*2=8 ∧ 20*(2:Nat)=40 ∧ (4:Nat)*5=20 ∧ (2:Nat)*2=4 := by decide
#print axioms waveRecursion
end R2456
