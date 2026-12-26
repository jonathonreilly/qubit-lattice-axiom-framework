import Std

namespace Strip2528

theorem incidence :
    (2 : Nat)*(4-1)*3=18 ∧ 2*(5-1)=(8 : Nat) ∧
    2*(5-1)*3=(24 : Nat) ∧ (4 : Nat)-1=3 ∧ 2-1=(1 : Nat) := by
  decide +kernel
#print axioms incidence

theorem chordSquare (a b c d : Int)
    (h : a*a+b*b+c*c+d*d=1) :
    (a-1)^2+b*b+c*c+d*d=2*(1-a) := by
  grind
#print axioms chordSquare

theorem anglePowers :
    (1 : Rat)/2 + 1 = 3/2 ∧ (3 : Rat)/2 + 1 = 5/2 ∧
    (5 : Rat)/2 - 3/2 = 1 ∧ (3 : Rat)/2 - 1/2 = 1 := by
  decide +kernel
#print axioms anglePowers

-- Compare the stationary Lipschitz resolvent before/after clearing n.
theorem siteAveraging (n a x : Int) :
    n*x-((n-1)*x+a) = x-a := by
  grind
#print axioms siteAveraging

-- Product rule for G = H*f*g in one component after using Delta H=H.
theorem tiltedProduct (h f g dh df dg lf lg : Int) :
    h*g*lf+h*f*lg+2*dh*df*g+2*dh*dg*f+2*h*df*dg =
    g*(h*lf+2*dh*df)+f*(h*lg+2*dh*dg)+2*h*df*dg := by
  grind
#print axioms tiltedProduct

-- Wr = r^3 Z^2 (M/Z)' = r^3 (Z M' - M Z').
theorem radialFlux (r z m dz dm ddz ddm : Int) :
    3*r^2*(z*dm-m*dz) + r^3*(dz*dm+z*ddm-dm*dz-m*ddz) =
    z*(r^3*ddm+3*r^2*dm-r^3*m) - m*(r^3*ddz+3*r^2*dz-r^3*z) := by
  grind
#print axioms radialFlux

-- Apply L=Delta_radial-1 to r Z'. RHS uses r times derivative of LZ.
-- r^2 L(r Z') == r^3 (LZ)' + 2 r^2 LZ + 2 r^2 Z.
theorem radialMass (r z a b c : Int) :
    r^2*(2*b+r*c)+3*r*(a+r*b)-r^3*a =
    (r^3*c+3*r^2*b-3*r*a-r^3*a) + 2*(r^2*b+3*r*a-r^2*z) + 2*r^2*z := by
  grind
#print axioms radialMass

theorem circleMean :
    (4 : Rat)*(1/2)*(1/2)=1 ∧ (8 : Rat)*(1/2)*(1/4)=1 := by
  decide +kernel
#print axioms circleMean

theorem betweenMeans (p a b : Int) :
    p*a^2+(1-p)*b^2-(p*a+(1-p)*b)^2=p*(1-p)*(a-b)^2 := by
  grind
#print axioms betweenMeans

theorem balanceTail (p a b : Int) (ha : 4*a ≤ p)
    (hb : 4*b < p) : 2*(a+b) < p := by
  omega
#print axioms balanceTail

theorem projectionError (x y m n : Int) :
    (x-y)-(m-n)=(x-m)-(y-n) := by
  omega
#print axioms projectionError

theorem correlationSign (p : Int) :
    (1-p)-p=1-2*p := by
  omega
#print axioms correlationSign

theorem shellSize (w : Int) :
    (w+1)^4-w^4 = 4*w^3+6*w^2+4*w+1 := by
  grind
#print axioms shellSize

theorem scales :
    (2 : Nat)*4=8 ∧ (2 : Nat)<3 ∧ 3<(4 : Nat) ∧
    2*(4 : Nat)<3*4 ∧ 1+(1 : Nat)=2 := by
  decide +kernel
#print axioms scales

theorem normExpansion (a b : Int) :
    (a-b)^2=a^2+b^2-2*a*b := by
  grind
#print axioms normExpansion

end Strip2528
