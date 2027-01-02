import Std

/- Exact algebra for the M 2543 report. No continuum or action input is
   asserted by this file. -/
namespace Escape2543

theorem spatialConstants :
    (3 : Nat) + 4 = 7 ∧ (7 : Nat) - 1 = 6 ∧
    (4 : Rat)/2 - 1 = 1 ∧ (3 : Rat)/2 - 1 = 1/2 ∧
    (1 : Rat)/3 - 1/5 = 2/15 ∧
    (1 : Rat)+3 = 4 ∧ (3 : Rat)/(5*4) = 3/20 ∧
    (2 : Rat)/5+2/3+4/15 = 4/3 ∧
    ((2 : Rat)/5)*(2/3) = 4/15 ∧
    (1 : Rat) + 4/3 = 7/3 ∧
    (7 : Rat)/3/2 = 7/6 := by
  decide +kernel
#print axioms spatialConstants

theorem shellConstants :
    (7 : Rat)/2 - 1 = 5/2 ∧
    (7 : Rat)/2 + 5/2 = 6 ∧ (4 : Rat)*2 = 8 ∧
    (8 : Rat)*3/4 = 6 ∧
    (4 : Nat)^3 = 64 ∧ ((1 : Rat)/16^3)/(1/4^3) = 1/64 ∧
    (2 : Rat)*6 - 7/2 = 17/2 ∧
    (10 : Rat)-17/2 = 3/2 ∧ (2 : Rat)^3 > 2^2 := by
  decide +kernel
#print axioms shellConstants

-- Parities of the ordered minors. A derivative column is multiplied by -8.
theorem signs :
    (-1 : Int)^(2*1/2)*(-8)>0 ∧
    (-1 : Int)^(2*1/2)*(-1)>0 ∧ (-1 : Int)^(2*1/2)<0 ∧
    (-1 : Int)^(3*2/2)*(-8)*(-1)^2>0 ∧
    (-1 : Int)^(3*2/2)*(-8)>0 ∧
    (-1 : Int)^(4*3/2)*(-8)*(-1)^2<0 ∧
    (-1 : Int)^2=1 := by
  decide +kernel
#print axioms signs

theorem bandConstants :
    (2 : Nat)^10 = 1024 ∧ (2 : Nat)^11 = 2048 ∧
    (2048 : Rat)*(1-127/128)/64 = 1/4 ∧
    (16 : Rat)/64 = 1/4 ∧ (1 : Rat)/4+1/2 = 3/4 ∧
    ((4 : Rat)/3)*(3/4) = 1 ∧ ((4 : Rat)/3)^3 > 2 ∧
    (1 : Rat)/2/64 = 1/128 ∧ (1 : Rat)/128 > 1/1024 := by
  decide +kernel
#print axioms bandConstants

theorem taylorConstants :
    (1 : Rat)/2+4/3=11/6 ∧
    (1 : Rat)/(2*2^2)-4/15= -17/120 ∧
    (1 : Rat)/(6*2^3)=1/48 ∧
    ((17 : Rat)/120)^2-4*(11/6)*(1/48)<0 := by
  decide +kernel
#print axioms taylorConstants

theorem waitConstants :
    (7 : Rat)/6*2=7/3 ∧ (7 : Rat)/3*(3/28)=1/4 ∧
    (7 : Rat)/3*(3/28)*2=1/2 ∧ (3 : Rat)/28/6=1/56 ∧
    (56 : Rat)*(3/28)/6=1 ∧ (56 : Nat)>2 ∧
    (3 : Rat)/28/(10*(1/2)) < 6 ∧ (1 : Rat)/(1+1)=1/2 := by
  decide +kernel
#print axioms waitConstants

theorem stripAndControls :
    (7 : Rat)/3*2=14/3 ∧ (14 : Rat)/3*(3/14)=1 ∧
    (3 : Rat)/7*(7/3)=1 ∧ (3 : Rat)/28*(14/3)=1/2 ∧
    ((3 : Rat)/2)^3 < 2^2 ∧
    ((2 : Rat)-2/3)*(3/2)=2 ∧
    (2 : Nat)*(5+1) = 12 ∧ (2 : Nat)*(4+1) = 10 ∧
    (2 : Nat)*(4-1) = 6 := by
  decide +kernel
#print axioms stripAndControls

variable {R : Type} [Lean.Grind.CommRing R]

theorem interpolation (a b k g q x y : R)
    (ha : a = 64 + q * (x - 64)) (hg : g = 6 + q * (k - 6))
    (hb : 64*b = 1 - q + 64*q*y) :
    (a-64)*(k-6)=(g-6)*(x-64) ∧
    (64*b-1)*(x-64)=(a-64)*(64*y-1) := by
  grind
#print axioms interpolation

theorem taylorPolynomial (z : R) :
    (240+120*z+30*z^2+5*z^3) - (240-320*z+64*z^2)
       = z*(440-34*z+5*z^2) ∧
    20*(440-34*z+5*z^2)=(10*z-34)^2+7644 := by
  grind
#print axioms taylorPolynomial

theorem gainSplit (f d n r : R) :
    f - n*r = f*(1-d*r)+(d*f-n)*r := by
  grind
#print axioms gainSplit

theorem squares (x y : R) :
    2*(x^2+y^2)-(x+y)^2=(x-y)^2 ∧
    (x-y)*(x+y)=x^2-y^2 := by
  grind
#print axioms squares

end Escape2543
