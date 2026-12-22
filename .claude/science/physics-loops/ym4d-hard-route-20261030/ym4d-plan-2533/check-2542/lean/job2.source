import Std

/- Finite identities and arithmetic, conditional on the analytic reductions. -/
namespace H2540

theorem orbitPowers :
    (4 : Int) + 2 - 1 = 5 ∧ (5 : Int) - 2 = 3 ∧ (5 : Int) + 2 = 7 ∧
    2 * (3/2 : Rat) = 3 ∧ 2 * (5/2 : Rat) = 5 ∧ 2 * (7/2 : Rat) = 7 ∧
    (1 : Rat)+3/2 = 5/2 ∧ (1 : Rat)+2*(3/2) = 4 ∧
    (1 : Rat)+5/2 = 7/2 ∧ (1 : Rat)+2*(5/2) = 6 ∧
    (4 : Rat)-5/2 = 3/2 ∧ (4-5/2 : Rat)/2 = 3/4 ∧
    (6 : Nat) + 4 = 10 ∧ (4 : Nat) + 4 = 8 := by
  decide +kernel
#print axioms orbitPowers

variable {R : Type} [Lean.Grind.CommRing R]

theorem evolutions (b g : R) :
    b - b * (2 - g + b) = b * (g - 1 - b) := by
  grind
#print axioms evolutions

theorem orbitVariance (a q n v : R) :
    ((2+a)*n + a*v - n^2) - (n + a*(v-n*q)) =
      n*((1+a+a*q)-n) := by
  grind
#print axioms orbitVariance

theorem covBudget (a q h j x n : R) :
    q*(a*h+a*j)-a*(1+q)*j = a*(q*h-j) ∧
    (1-q)-(n*(1-q)-2*x*q) =
      2*x*(q-(n-1)*j) + (1-n)*(1-q-2*x*j) ∧
    1+a+a*q + a*(1-q) = 1+2*a := by
  grind
#print axioms covBudget

theorem totalVariance (s n u : R) :
    (s-u)^2 = (s-n)^2 + 2*(s-n)*(n-u)+(n-u)^2 := by
  grind
#print axioms totalVariance

theorem threshold (b p t u a : R) :
    t*u*(b*p) - a*t*(u-t) = t*((b*p-a)*u+a*t) ∧
    a*u + (b-a)*t = b*u - (b-a)*(u-t) := by
  grind
#print axioms threshold

theorem chargeConstants :
    (8 : Rat) / 2 = 4 ∧ (14 : Rat) / 2 = 7 ∧
    (2 : Rat)*2*6 = 24 ∧ (2 : Rat)^2 = 4 ∧
    (1 : Rat)+4 = 5 ∧ (1 : Rat)/(1-1/2) = 2 ∧
    (4 : Rat)*2 = 8 ∧ (4 : Rat)+3 = 7 := by
  decide +kernel
#print axioms chargeConstants

theorem mirrors (d e x y : R) :
    (x-y)*(e-d) = -((x-y)*(d-e)) ∧
    ((d*d)*(d*d)) = d^4 ∧
    (d+e)^2 - 2*d*e = d^2+e^2 := by
  grind
#print axioms mirrors

theorem slots (j : Nat) :
    (j+1)*(j+1) = (j+1)*j+(j+1) := by
  grind
#print axioms slots

theorem angularMinor (p q x y : R) :
    (p*y-q*x)^2 = p^2*y^2 + q^2*x^2 - 2*(p*q)*(x*y) := by
  grind
#print axioms angularMinor

theorem rareConstants :
    ((1/4 : Rat)^4 = 1/256) ∧
    ((1/4 : Rat)+1/4)^2 = 1/4 ∧
    (1 : Rat)-1/4 = 3/4 ∧ (3/4 : Rat)*(4/3) = 1 ∧
    (1/2 : Rat)^4 = 1/16 ∧ 2*(1/2 : Rat) = 1 := by
  decide +kernel
#print axioms rareConstants

theorem completion (b g x : R) :
    b*g + x^2-4-b*(1+2*x) = b*(g-1-b)-4+(x-b)^2 ∧
    5*x^2-20 = 5*(x^2-4) := by
  grind
#print axioms completion

theorem trim (x c e : R) :
    (x+c)-(1-e)*c = x+e*c ∧
    3*((8+x)^2-1)-(8+x)*(1+2*(8+x)) = x^2+15*x+53 ∧
    (8+x)^2-2 = x^2+16*x+62 := by
  grind
#print axioms trim

theorem aperture (L t a r : R) :
    (L+t-a)^2-(L^2+r^2) = 2*L*(t-a)+(t-a)^2-r^2 ∧
    (2*t)-t = t := by
  grind
#print axioms aperture

theorem waveAndGap :
    (3 : Nat)+1 = 4 ∧ (4 : Nat)-1 = 3 ∧
    (2 : Rat)*(1/2) = 1 ∧ (8 : Rat)/(2:Rat) = 4 := by
  decide +kernel
#print axioms waveAndGap

theorem thinPowers :
    (1 : Rat)-1/3 = 2/3 ∧ 2*(1/3 : Rat) = 2/3 ∧
    (2 : Rat)*(2/3) + 3*(1/3) + 4*(1/3) - 1/3 = 10/3 ∧
    (1 : Rat)-3/2 < 0 ∧ (2 : Rat)-3/2 > 0 ∧ 3-(3/2 : Rat) > 0 ∧
    (1 : Rat)-1/2 > 0 ∧ (1 : Rat)-3/2 = -(1/2) ∧
    (1 : Rat)/2+3/2 = 2 := by
  decide +kernel
#print axioms thinPowers

theorem superthin (L z : R) :
    L^2-(L-z)*(L+z) = z^2 ∧
    L^2-L*(L+z) = -z*L := by
  grind
#print axioms superthin

theorem layers (r : R) :
    r^3-7*r+6 = (r-1)*(r-2)*(r+3) := by
  grind
#print axioms layers

theorem layerScales :
    (1 : Rat) + 6 = 7 ∧ (2 : Rat)^2 + 6/2 = 7 ∧
    (6 : Rat)*2 = 12 ∧ (4 : Rat)^2 = 16 ∧
    (8 : Rat)/2 = 4 ∧ (4 : Rat)^2 / 8 = 2 ∧
    (6 : Rat)*(1-1/2) = 3 ∧ (6 : Rat)/4 = 3/2 ∧
    (1 : Rat)+7/2 = 9/2 ∧ 2*(1/2 : Rat) = 1 := by
  decide +kernel
#print axioms layerScales

theorem flatTail :
    (1 : Rat)/(5/2+1) = 2/7 ∧ (1 : Rat)/(5/2+2) = 2/9 ∧
    1 - (2/9 : Rat)/(2/7) = 2/9 ∧ (5 : Rat)/2+1 = 7/2 ∧
    (10 : Int) + 2 = 12 ∧ (4 : Int) + 3 - 1 = 6 := by
  decide +kernel
#print axioms flatTail

theorem radialPrice :
    (6 : Int)-2 = 4 ∧ (6 : Int)+2 = 8 ∧
    (2 : Rat)/4/8^2 < 1/4 ∧
    (2 : Int)*4 = 8 ∧ (8 : Int)^2 = 64 ∧
    (1 : Rat)/(7*6) < 1/4 ∧ (5 : Rat)/(64^2*8) < 1/4 ∧
    (1 : Rat)/4 + 1/4 = 1/2 ∧ ((1 : Rat)/4+1/4)^2 = 1/4 ∧
    (1 : Rat)/2+1/4 < 1 ∧ 7 < (4 : Rat)*8 ∧
    (5 : Int)*8^2-20 > 2*8+3 := by
  decide +kernel
#print axioms radialPrice

theorem signedWeights (x a : R) :
    (7*x)*x + (5*x^2-20)-(7*x)*(1+2*x) = -2*x^2-7*x-20 ∧
    5*(8+a)^2-20-(2*(8+a)+3) = 5*a^2+78*a+281 := by
  grind
#print axioms signedWeights

theorem spatialCheck (b g : R) :
    35*b*g - (5*b)^2 = 35*(b*(g-1-b))+10*b^2+35*b ∧
    35-25 = (10 : Int) := by
  grind
#print axioms spatialCheck

end H2540
