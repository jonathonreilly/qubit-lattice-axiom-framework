import Std
/-! Quaternion algebra behind the plaquette Hessian with all four increments, its negative part, and the mixed block. -/
namespace Quat
structure Q where (a b c d : Rat)
def mul (x y : Q) : Q := ⟨x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d, x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,
  x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b, x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a⟩
def im (b c d : Rat) : Q := ⟨0,b,c,d⟩
/-- triple product Im P . (b x c) -/
def tri (p : Q) (b1 b2 b3 c1 c2 c3 : Rat) : Rat :=
  p.b*(b2*c3-b3*c2) + p.c*(b3*c1-b1*c3) + p.d*(b1*c2-b2*c1)
/-- pair term: Re(b c P) = -(b.c) Re P - Im P.(b x c) -/
theorem pair (p : Q) (b1 b2 b3 c1 c2 c3 : Rat) :
    (mul (mul (im b1 b2 b3) (im c1 c2 c3)) p).a = -(b1*c1+b2*c2+b3*c3)*p.a - tri p b1 b2 b3 c1 c2 c3 := by
  simp only [mul, im, tri]; grind
#print axioms pair
/-- the square of a sum of four vectors against the pair terms: the scalar part of the displayed second derivative -/
theorem fourSquare (p b1 b2 b3 c1 c2 c3 d1 d2 d3 e1 e2 e3 : Rat) :
    p*((b1^2+b2^2+b3^2)+(c1^2+c2^2+c3^2)+(d1^2+d2^2+d3^2)+(e1^2+e2^2+e3^2))
     + 2*p*((b1*c1+b2*c2+b3*c3)+(b1*d1+b2*d2+b3*d3)+(b1*e1+b2*e2+b3*e3)+(c1*d1+c2*d2+c3*d3)+(c1*e1+c2*e2+c3*e3)+(d1*e1+d2*e2+d3*e3))
    = p*((b1+c1+d1+e1)^2+(b2+c2+d2+e2)^2+(b3+c3+d3+e3)^2) := by grind
#print axioms fourSquare
theorem le_of_sq {y z : Rat} (hz : 0 ≤ z) (h : y^2 ≤ z^2) : y ≤ z := by
  rcases (Rat.le_total (a := y) (b := z)) with h1 | h1
  · exact h1
  · have h2 : 0 ≤ (y - z) * (y - z) := by
      have : 0 ≤ y - z := by grind
      exact Rat.mul_nonneg this this
    have h3 : 0 ≤ (y - z) * z := Rat.mul_nonneg (by grind) hz
    have h4 : (y - z) * (y - z) = 0 := by grind
    have h5 : y - z = 0 := by
      rcases Rat.mul_eq_zero.mp h4 with h | h <;> exact h
    grind
#print axioms le_of_sq
theorem sq_nonneg (x : Rat) : 0 ≤ x^2 := by
  rcases (Rat.le_total (a := 0) (b := x)) with h | h
  · have := Rat.mul_nonneg h h; grind
  · have : 0 ≤ (-x)*(-x) := Rat.mul_nonneg (by grind) (by grind)
    grind
#print axioms sq_nonneg
/-- one cross term: 2 Im P.(b x c) <= s(|b|^2+|c|^2) when s >= |Im P| -/
theorem cross (p : Q) (b1 b2 b3 c1 c2 c3 s : Rat) (hs : 0 ≤ s) (hp : p.b^2+p.c^2+p.d^2 ≤ s^2) :
    2 * tri p b1 b2 b3 c1 c2 c3 ≤ s*((b1^2+b2^2+b3^2)+(c1^2+c2^2+c3^2)) := by
  have B0 : 0 ≤ (b1^2+b2^2+b3^2)+(c1^2+c2^2+c3^2) := by
    have := sq_nonneg b1; have := sq_nonneg b2; have := sq_nonneg b3
    have := sq_nonneg c1; have := sq_nonneg c2; have := sq_nonneg c3; grind
  apply le_of_sq (Rat.mul_nonneg hs B0)
  -- X = b x c ; (Q.X)^2 + |Q x X|^2 = |Q|^2 |X|^2 ; |X|^2 + (b.c)^2 = |b|^2|c|^2 ; 4|b|^2|c|^2 + (|b|^2-|c|^2)^2 = (|b|^2+|c|^2)^2
  have X0 : 0 ≤ (b2*c3-b3*c2)^2+(b3*c1-b1*c3)^2+(b1*c2-b2*c1)^2 := by
    have := sq_nonneg (b2*c3-b3*c2); have := sq_nonneg (b3*c1-b1*c3); have := sq_nonneg (b1*c2-b2*c1); grind
  have h1 : (tri p b1 b2 b3 c1 c2 c3)^2 ≤ (p.b^2+p.c^2+p.d^2)*((b2*c3-b3*c2)^2+(b3*c1-b1*c3)^2+(b1*c2-b2*c1)^2) := by
    have k1 := sq_nonneg (p.b*(b3*c1-b1*c3)-p.c*(b2*c3-b3*c2))
    have k2 := sq_nonneg (p.b*(b1*c2-b2*c1)-p.d*(b2*c3-b3*c2))
    have k3 := sq_nonneg (p.c*(b1*c2-b2*c1)-p.d*(b3*c1-b1*c3))
    simp only [tri]; grind
  have h2 : (p.b^2+p.c^2+p.d^2)*((b2*c3-b3*c2)^2+(b3*c1-b1*c3)^2+(b1*c2-b2*c1)^2)
      ≤ s^2*((b2*c3-b3*c2)^2+(b3*c1-b1*c3)^2+(b1*c2-b2*c1)^2) := Rat.mul_le_mul_of_nonneg_right hp X0
  have h3 : 0 ≤ s^2*(4*(b1*c1+b2*c2+b3*c3)^2 + ((b1^2+b2^2+b3^2)-(c1^2+c2^2+c3^2))^2) := by
    apply Rat.mul_nonneg (sq_nonneg s)
    have := sq_nonneg (b1*c1+b2*c2+b3*c3); have := sq_nonneg ((b1^2+b2^2+b3^2)-(c1^2+c2^2+c3^2)); grind
  grind
#print axioms cross
/-- the mixed block of one plaquette occurrence has norm at most one: Re(b c P)^2 <= |b|^2 |c|^2 |P|^2 -/
theorem mixed (p : Q) (b1 b2 b3 c1 c2 c3 : Rat) :
    (mul (mul (im b1 b2 b3) (im c1 c2 c3)) p).a^2
      ≤ (b1^2+b2^2+b3^2)*(c1^2+c2^2+c3^2)*(p.a^2+p.b^2+p.c^2+p.d^2) := by
  have k1 := sq_nonneg (mul (mul (im b1 b2 b3) (im c1 c2 c3)) p).b
  have k2 := sq_nonneg (mul (mul (im b1 b2 b3) (im c1 c2 c3)) p).c
  have k3 := sq_nonneg (mul (mul (im b1 b2 b3) (im c1 c2 c3)) p).d
  simp only [mul, im] at *; grind
#print axioms mixed
end Quat
