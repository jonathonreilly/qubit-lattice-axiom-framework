import Std

namespace CutPrice

-- Finite incidence and coefficient arithmetic. The geometric identifications
-- and analytic inequalities producing the inputs are in the written proof.
theorem incidence :
    2 * (4 - 1) = (6 : Nat) ∧ 2 * (3 - 1) = (4 : Nat) ∧
    4 * 3 + 2 = (14 : Nat) ∧ 4 * (4 - 1) = (2 * 6 : Nat) ∧
    (2 : Nat) ^ (4 - 2) = 4 ∧ 6 * 3 * 2 ^ 3 = (144 : Nat) := by
  decide +kernel
#print axioms incidence

theorem localConstants :
    4 + 3 = (7 : Nat) ∧ 3 + 2 = (5 : Nat) ∧ 4*7 + 2*2 = (32 : Nat) ∧
    4*3+2 = (14 : Nat) ∧ 2*14 ≤ (32 : Nat) ∧ (1+32)*32 = (1056 : Nat) ∧
    2*1056 = (2112 : Nat) ∧ 2*6 = (12 : Nat) := by
  decide +kernel
#print axioms localConstants

theorem localizationConstants :
    2*2^3*4 = (64 : Nat) ∧ (4 : Nat) ≤ 64 ∧ 64*14 = (2*448 : Nat) ∧
    448+1 = (449 : Nat) ∧ 2*449 = (898 : Nat) := by
  decide +kernel
#print axioms localizationConstants

theorem tailConstants :
    4^2 = (2*8 : Nat) ∧ 6*8 = (48 : Nat) ∧ 3*4 = (2*6 : Nat) ∧
    4*2 = (8 : Nat) ∧ 8*32^2 = (8192 : Nat) ∧ 8192*32 = (262144 : Nat) ∧
    6+1+25 = (32 : Nat) ∧ 8+17 = (25 : Nat) := by
  decide +kernel
#print axioms tailConstants

theorem reserve (q : Rat) :
    1-q+q^2/6-1/6 = (1-q)*(5-q)/6 := by grind
#print axioms reserve

theorem diagonalScaling (b : Rat) :
    1+b/6+b/6 = 1+b/3 ∧ 2*b+6 = 6*(1+b/3) := by grind
#print axioms diagonalScaling

-- Real part of (a b) P, with a and b imaginary quaternions.
def re3 (a b c d e f p x y z : Rat) : Rat :=
  -(a*d+b*e+c*f)*p - (b*f-c*e)*x - (c*d-a*f)*y - (a*e-b*d)*z

theorem twoIncrements (a b c d e f p x y z : Rat) :
    p*(a^2+b^2+c^2+d^2+e^2+f^2) - 2*re3 a b c d e f p x y z =
    p*((a+d)^2+(b+e)^2+(c+f)^2) +
    2*((b*f-c*e)*x+(c*d-a*f)*y+(a*e-b*d)*z) := by
  unfold re3
  grind
#print axioms twoIncrements

theorem temporal (t a b m : Rat) :
    t*(a+b)-2*m+(1-t)*(a+b) = a+b-2*m := by grind
#print axioms temporal

theorem latentPrice (d m v : Rat) :
    m*(d*v)^2-d*m*v^2 = d*(d-1)*m*v^2 := by grind
#print axioms latentPrice

theorem spectralSquare (a b w : Rat) :
    a*(2*b*w-a*w^2) = b^2-(b-a*w)^2 := by grind
#print axioms spectralSquare

theorem mixedLocalization (x y m : Rat) :
    2*x*y*m - (x^2+y^2)*m = -(x-y)^2*m := by grind
#print axioms mixedLocalization

theorem overlapSquare (x y : Rat) :
    2*x^2 + y^2/2 - (x+y/2)^2 = (x-y/2)^2 := by grind
#print axioms overlapSquare

theorem absorb (p box slow : Rat) :
    2*(p - (2*box + 2*slow + p/2)) = p-4*(box+slow) := by grind
#print axioms absorb

theorem resolventExpansion (p u d : Rat) :
    (d*p+u*p)^2 = d*((d+u)*p^2+u*p^2)+(u*p)^2 := by grind
#print axioms resolventExpansion

theorem localSlack (r t : Rat) :
    1056*r^3*t - (1+32*r^2)*32*r*t = 32*r*t*(r^2-1) := by grind
#print axioms localSlack

theorem passToPrice (slow allowance error : Rat) :
    slow+2*(6*allowance+1056*error) =
      slow+12*allowance+2112*error := by grind
#print axioms passToPrice

theorem consumerConstants :
    (12 : Nat)+1 = 13 ∧ (2112 : Nat)*6 = 12672 := by
  decide +kernel
#print axioms consumerConstants

-- The two entries are the multipliers at the ends of one mixed block.
def total (f : Rat × Rat → Rat) : List (Rat × Rat) → Rat
  | [] => 0
  | h :: t => f h + total f t

theorem localizedPair (l : List (Rat × Rat)) (m : Rat) :
    total (fun p => 2*p.1*p.2*m) l =
      (total (fun p => p.1^2) l + total (fun p => p.2^2) l)*m -
      total (fun p => (p.1-p.2)^2*m) l := by
  induction l with
  | nil =>
    simp only [total]
    grind
  | cons h t ih =>
    simp only [total]
    rw [ih]
    grind
#print axioms localizedPair

theorem replica (a b x y : Rat) :
    ((a+b)-(x+y))^2 - (a-x)^2 - (b-y)^2 = 2*(a-x)*(b-y) := by grind
#print axioms replica

theorem freeBridge (z x : Rat) :
    1+z^2-2*z*x = (1-z)^2+2*z*(1-x) ∧
    2*(1-x)-(1-x^2) = (1-x)^2 := by grind
#print axioms freeBridge

end CutPrice
