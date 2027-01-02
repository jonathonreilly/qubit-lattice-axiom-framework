import Std
/-! Row 2546, check 0.  Polynomial identities behind (11), and the sign test from its posterior. -/
namespace CheckB
/-- Moving twice along an imaginary direction u multiplies by -|u|^2.  So every linear coordinate of a
unit quaternion has second derivative -|u|^2 times itself along x*exp(tu).  Components of (x u) u. -/
theorem second_derivative (a b c d p q r va vb vc vd : Rat) :
    let y0 := -b*p-c*q-d*r
    let y1 := a*p+c*r-d*q
    let y2 := a*q-b*r+d*p
    let y3 := a*r+b*q-c*p
    (-y1*p-y2*q-y3*r)*va + (y0*p+y2*r-y3*q)*vb + (y0*q-y1*r+y3*p)*vc + (y0*r+y1*q-y2*p)*vd
      = -(p*p+q*q+r*r)*(a*va+b*vb+c*vc+d*vd) := by grind
#print axioms second_derivative
/-- Re(x w) is the scalar product of x with conj w; Re(conj x w) is the scalar product of x with w -/
theorem trace_is_dot (a b c d e f g h : Rat) :
    a*e-b*f-c*g-d*h = a*e+b*(-f)+c*(-g)+d*(-h) ∧
    a*e-(-b)*f-(-c)*g-(-d)*h = a*e+b*f+c*g+d*h := by grind
#print axioms trace_is_dot
/-- the staple is again a unit quaternion -/
theorem norm_mul (a b c d e f g h : Rat) :
    (a*e-b*f-c*g-d*h)^2+(a*f+b*e+c*h-d*g)^2+(a*g-b*h+c*e+d*f)^2+(a*h+b*g-c*f+d*e)^2
      = (a^2+b^2+c^2+d^2)*(e^2+f^2+g^2+h^2) := by grind
#print axioms norm_mul
/-! Sign test.  All three numbers are twice the expectation over the fair posterior sign z. -/
def sumTo (f : Nat → Int) (n : Nat) : Int := Nat.rec 0 (fun k r => f k + r) n
def joint (m : Nat) : Int := (sumTo (fun _ => 1) m)*(sumTo (fun _ => 1) m) + (sumTo (fun _ => -1) m)*(sumTo (fun _ => -1) m)
def entry : Int := 1*1 + (-1)*(-1)
def diagPrice (m : Nat) : Int := sumTo (fun _ => 2*(1+6*1) + entry) m
def offSum (m : Nat) : Int := sumTo (fun i => sumTo (fun l => bif i == l then 0 else entry) m) m
theorem sign_test : joint 9 = 162 ∧ diagPrice 9 = 144 ∧ offSum 9 = 144 ∧
    diagPrice 9 < joint 9 ∧ joint 9 ≤ diagPrice 9 + offSum 9 ∧ joint 8 = diagPrice 8 := by decide +kernel
#print axioms sign_test
end CheckB
