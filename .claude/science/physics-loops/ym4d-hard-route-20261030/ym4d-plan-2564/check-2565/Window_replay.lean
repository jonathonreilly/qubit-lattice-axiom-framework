import Std

/- Polynomial certificates over integers after clearing denominators.
   The continuous Hilbert space, geometry, and limits are hand arguments. -/
namespace Window

theorem cross_pair (x y z a b c d e f : Int) :
    (y*c-z*b)*d + (z*a-x*c)*e + (x*b-y*a)*f =
      x*(b*f-c*e) + y*(c*d-a*f) + z*(a*e-b*d) := by
  grind
#print axioms cross_pair

theorem adaptive_zero (a b c d e f : Int) :
    a*(b*f-c*e) + b*(c*d-a*f) + c*(a*e-b*d) = 0 := by
  grind
#print axioms adaptive_zero

theorem square_score (u d n : Int) :
    (u-d)^2 - (n^2+d^2) = u^2 - 2*u*d - n^2 := by
  grind
#print axioms square_score

theorem overlap_projection (x y : Int) :
    2*(x^2+y^2)-(x-y)^2 = (x+y)^2 := by
  grind
#print axioms overlap_projection

theorem doubled_lift_slack (a b : Int) :
    4*b^2 + 5*a^2 - (a^2 + 2*(b+a)^2) = 2*(b-a)^2 := by
  grind
#print axioms doubled_lift_slack

theorem threshold_slack (c d u v x y r : Int) :
    (4*v*c+u*(d-c))*y - 4*(u*d-v*(d-c))*x =
    4*(v*(c*y+(d-c)*x)-u*(d*x-(d-c)*r)) + u*(d-c)*(y-4*r) := by
  grind
#print axioms threshold_slack

theorem threshold_pos (c d u v x y r : Int) (hu : 0 ≤ u)
    (hd : c ≤ d) (hr : 4*r ≤ y)
    (ha : u*(d*x-(d-c)*r) ≤ v*(c*y+(d-c)*x)) :
    4*(u*d-v*(d-c))*x ≤ (4*v*c+u*(d-c))*y := by
  have h1 : 0 ≤ u*(d-c)*(y-4*r) :=
    Int.mul_nonneg (Int.mul_nonneg hu (by omega)) (by omega)
  have h2 := threshold_slack c d u v x y r
  omega
#print axioms threshold_pos

theorem circle_bound (x y : Int) :
    2*x*y ≤ x^2 + y^2 := by
  have h : 0 ≤ (x-y)*(x-y) := by
    by_cases a : y ≤ x
    · exact Int.mul_nonneg (by omega) (by omega)
    · have b : 0 ≤ (y-x)*(y-x) := Int.mul_nonneg (by omega) (by omega)
      have e : (x-y)*(x-y) = (y-x)*(y-x) := by grind
      omega
  have e : (x-y)*(x-y) = x^2 + y^2 - 2*x*y := by grind
  omega
#print axioms circle_bound

theorem positive_energy_factor (x y : Int) :
    x^2 - 2*x*y + y^2 = (x-y)^2 := by
  grind
#print axioms positive_energy_factor

end Window
