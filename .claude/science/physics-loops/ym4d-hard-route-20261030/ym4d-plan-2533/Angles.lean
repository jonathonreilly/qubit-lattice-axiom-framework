import Std

/- Arithmetic and polynomial identities only. No QFT imports. -/
namespace Angles2533

theorem scales :
    (3 : Nat) + 1 = 4 ∧ 4 + 4 + 2 = (10 : Nat) ∧
    (2 : Nat) + 2 + 3*2 = 10 ∧
    (2 : Rat) / 3 + 1/3 = 1 ∧ 2*(1/3 : Rat) = 2/3 ∧
    (3 : Rat)/2 * 2 < 4 ∧ (3 : Rat)/2 * (3/2) > 2 ∧
    (1/2 : Rat)/2 ≤ 1/2 ∧ 2 * (1/16 : Rat) = 1/8 ∧
    (3 : Nat)*2 ≤ 2^3 ∧ 1+3 = (4 : Nat) := by
  decide +kernel
#print axioms scales

theorem geometricColumn (i k : Nat) (h : i ≤ k+1) :
    i+1 ≤ k+2 ∧ (k+2-i)+1 = k+1+2-i := by
  omega
#print axioms geometricColumn

theorem visits :
    (2 : Rat) - 1/2 = 3/2 ∧
    2*(1 - (1/2 : Rat)/2) = 3/2 ∧ 3 * 2 < (2 : Nat)^3 := by
  decide +kernel
#print axioms visits

theorem twoTents {R : Type} [Lean.Grind.CommRing R] (a b c d : R) :
    2*(a-b)-(b-d) = 2*(a+c-2*b)+(b+d-2*c) := by
  grind
#print axioms twoTents

theorem direction {R : Type} [Lean.Grind.CommRing R] (p q x y : R) :
    (p*y-q*x)^2 = p^2*y^2 + q^2*x^2 - 2*(p*q)*(x*y) := by
  grind
#print axioms direction

theorem probe :
    ((4 : Rat)-1)/3 = 1 ∧ 2*(1/2 : Rat)=1 ∧
    (0+2 : Rat)*1=2 ∧ (4 : Nat) = 2*2 ∧
    (4 : Nat)*3/2 = 6 ∧ (3 : Nat)*2/2 = 3 := by
  decide +kernel
#print axioms probe

theorem hessian :
    (-2 : Rat) / 4 = -(1/2) ∧ (8 : Rat) / 4 = 2 ∧
    (-2 : Rat) * (-(1/2)) = 1 ∧ (1 : Rat)-2 = -1 := by
  decide +kernel
#print axioms hessian

theorem maxwell :
    (4 : Int)-2=2 ∧ (2 : Int)*6=12 ∧ (8 : Int)*12=96 ∧
    (2 : Int)+4=6 ∧ (2 : Int)+2^2=6 ∧
    (3 : Int)*2*(2*(2*6)-2*6)=72 ∧ (0 : Int)<72 ∧ (0 : Int)<96 := by
  decide +kernel
#print axioms maxwell

theorem bidegree (k j : Nat) (h : 2*k + j = 4) (hk : k ≠ 1) (hz : k ≠ 0) :
    k = 2 ∧ j = 0 := by
  omega
#print axioms bidegree

theorem pairing (m b c a n E : Nat)
    (order : n = a+b+2*c) (closed : 2*m+a+3*b+4*c = 2*E) :
    n % 2 = 0 := by
  omega
#print axioms pairing

theorem units {R : Type} [Lean.Grind.CommRing R] (u v f z w : R) :
    (z^2*u)*(w^2*v)^2*f^2 = u*v^2*(z*w^2*f)^2 := by
  grind
#print axioms units

theorem quadratic {R : Type} [Lean.Grind.CommRing R] (u v f a b c d : R) :
    let l := 2*a + 4*c
    let top := u + (a^2+2*b) + 2*(v+c^2+2*d) + (2*c)^2 + 2*a*(4*c)
    let bot := 2*(f+b+c^2+2*d+a*(2*c)) + (a+2*c)^2
    l = 2*(a+2*c) ∧ top-bot = u+2*v-2*f := by
  grind
#print axioms quadratic

theorem weights :
    (1 : Rat)/72 = 2/144 ∧ (2 : Rat)/96 = 3/144 ∧
    (1 : Rat) / 144 / (2*(11/48)) = 1/66 ∧ (0 : Rat) < 1/66 := by
  decide +kernel
#print axioms weights

theorem powers :
    (4 : Nat)/2 = 2 ∧ (6 : Nat)/2 = 3 ∧
    (1 : Rat)/2 / (1/2)^2 = 2 ∧ (2 : Rat)/2 / (1/2)^3 = 8 ∧
    (2 : Nat)*3 = 3*2 := by
  decide +kernel
#print axioms powers

end Angles2533
