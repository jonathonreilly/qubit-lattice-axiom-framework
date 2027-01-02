import Std

namespace R2585Projected

theorem complete (d w : Int) :
    (12*d-w)^2-w^2 = 24*(6*d^2-d*w) := by
  grind
#print axioms complete

-- Coefficients for the two conditional replacements.
theorem product (x y : Int) :
    36-(6-x)*(6-y)=6*(x+y)-x*y := by
  grind
#print axioms product

-- The pinched product and the subtraction of the free curl term.
theorem deficit (e u v a b : Int) :
    6*(u-2*e*v+e^2*a)-(6*u-e*(6*v+b)) =
      e*(-6*v+b)+6*e^2*a := by
  grind
#print axioms deficit

-- Constant term of the second and third powers of 8-M for four independent axes.
theorem coefficients :
    2*4=8 ∧ 3*(8^2+8)=4*54 ∧ 3*(8^3+3*8*8)=4*528 ∧
    8*6+6=54 ∧ 8*6+8*6=96 ∧ 54^2+2*(96-54)=3000 ∧
    6*528-3000=6*28 ∧ 24^2*54=31104 ∧
    31104 < (28-20)*4096 ∧ 24 < 4096 := by
  decide +kernel
#print axioms coefficients

theorem moments (m : Int) :
    (8-m)^2=64-16*m+m^2 ∧
    (8-m)^3=512-192*m+24*m^2-m^3 := by
  constructor <;> grind
#print axioms moments

theorem evens (m n : Int) :
    (8-m)*(6-n)+(8+m)*(6+n)=2*(48+m*n) := by
  grind
#print axioms evens

theorem denominators : 6*24=12^2 ∧ 7+1=8 ∧ 8*6=48 ∧
    (8:Nat)*15 < 7*15 + 16 := by
  decide +kernel
#print axioms denominators

end R2585Projected
