import Std

namespace R2585Companions

theorem one_step (a b : Int) :
    4*(a-b)*(a^3-b^3)-3*(a^2-b^2)^2=(a-b)^4 := by
  grind
#print axioms one_step

-- The unit vector, its square and its third and fourth moments.
theorem residual (d c : Int) :
    (d+1)+1+c^2-2-2*c*c=d-c^2 := by
  grind
#print axioms residual

theorem companion (m c u : Int) :
    4*u*m-3*u*c^2=u*(4*m-3*c^2) := by
  grind
#print axioms companion

-- X=F(x0), Y=F(xm), s=r^m, E[Y|x0]=s*X.
theorem centered (x y s : Int) :
    (x*y-s*x^2)^2=x^2*y^2-2*s*x^3*(y-s*x)-s^2*x^4 := by
  grind
#print axioms centered

-- If q = floor(D*b/a), a/b = 1+x.
theorem step_size (D a b q : Nat) (hq : 1 ≤ q)
    (hu : D*b < (q+1)*a) : D*b ≤ 2*q*a := by
  have h : q+1 ≤ 2*q := by omega
  exact Nat.le_trans (Nat.le_of_lt hu) (Nat.mul_le_mul_right a h)
#print axioms step_size

-- Cell count, contraction, and changes of exponent in the integrated prices.
theorem prices :
    2*2=4 ∧ 3*2=6 ∧ 3*4=12 ∧ 3*32=96 ∧
    2*3<3*3 ∧ 1*6=2*3 ∧ 2*13=26 ∧ 2*32=64 ∧
    3*2+3=9 ∧ 4*3=12 ∧ 4*8=32 := by
  decide +kernel
#print axioms prices

-- Independent count of the row of the pinched square in (X4).
-- Single axis i for the first step or a transverse one. The second
-- step must be transverse. Split the paths by endpoint.
theorem endpoints :
    2*3 + 2*3 + 2*2*3 + 2*(4*3) = 8*6 ∧
    (48+2*3)^2+2*3+2*2*3+4*3*2^2=2982 ∧
    2982 ≤ 3000 ∧ 6*(528-31)=2982 := by
  decide +kernel
#print axioms endpoints
end R2585Companions
