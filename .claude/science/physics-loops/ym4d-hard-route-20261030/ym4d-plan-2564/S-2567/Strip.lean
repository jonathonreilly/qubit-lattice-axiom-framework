import Std

/- Arithmetic and finite identities for the strip estimates.
   No axiom for any analytic or probabilistic estimate is used. -/
namespace Strip

-- Orthogonal completion by Y, iY, jY and kY after clearing denominators.
theorem ambient_frame (r s t u w x y z : Int) :
    (r*w+s*x+t*y+u*z)^2 + (-s*w+r*x-u*y+t*z)^2 +
    (-t*w+u*x+r*y-s*z)^2 + (-u*w-t*x+s*y+r*z)^2 =
    (r^2+s^2+t^2+u^2)*(w^2+x^2+y^2+z^2) := by
  grind
#print axioms ambient_frame

def turn (v : Int × Int × Int × Int) : Int × Int × Int × Int :=
  (-v.2.1,v.1,-v.2.2.2,v.2.2.1)

theorem second_turn (r s t u : Int) :
    turn (turn (r,s,t,u)) = (-r,-s,-t,-u) := by
  simp [turn]
#print axioms second_turn

-- Product derivative for the missing direction in (3).
theorem missing_slot (a b c d e f i j k x y z p q r : Int)
    (hi : d = -i) (hj : e = -j) (hk : f = -k) :
    -(d*x+e*y+f*z+a*p+b*q+c*r) + a*p+b*q+c*r = i*x+j*y+k*z := by
  subst d
  subst e
  subst f
  grind
#print axioms missing_slot

theorem derivative_square (x y : Int) :
    2*(x^2-2*x*y+y^2) = 2*(x-y)^2 := by grind
#print axioms derivative_square

-- After normalization a Young inequality used for (6) and (10).
theorem absorption (x y : Int) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (h : 4*x^2 ≤ y^2 + 2*y*x) : x ≤ y := by
  by_cases hgt : x ≤ y
  · exact hgt
  have bp : 0 < (x-y)*(4*x+2*y) := Int.mul_pos (by omega) (by omega)
  have sy : 0 ≤ y*y := Int.mul_nonneg hy hy
  have id : 4*x^2 - (y^2+2*y*x) = (x-y)*(4*x+2*y)+y*y := by grind
  omega
#print axioms absorption

-- Endpoint test in (20) and completing the score square.
theorem sphere_score (a b r : Int) :
    (b^2-a^2)-3*a^2 = b^2-4*a^2 ∧
    (r-b)^2 = r^2-2*r*b + b^2 := by
  constructor <;> grind
#print axioms sphere_score

-- Cleared Bernoulli bound for theta and eta, for all numbers of steps.
theorem power_deficit (q r : Nat) (hr : r ≤ q) (steps : Nat) :
    q * q^steps ≤ q * r^steps + steps * (q-r) * q^steps := by
  induction steps with
  | zero => simp
  | succ n ih =>
    have e : q * q^(n+1) = r*(q*q^n) + (q-r)*q*q^n := by
      rw [Nat.pow_succ]
      have h : q = r + (q-r) := by omega
      calc
        q * (q^n*q) = q*q^n*q := by grind
        _ = q*q^n*(r+(q-r)) := by rw [← h]
        _ = _ := by grind
    rw [e, Nat.pow_succ, Nat.pow_succ]
    have a := Nat.mul_le_mul_left r ih
    have b := Nat.mul_le_mul_left (n*(q-r)*q^n) hr
    calc
      _ ≤ r*(q*r^n + n*(q-r)*q^n) + (q-r)*q*q^n :=
        Nat.add_le_add_right a _
      _ = r*(q*r^n) + (q-r)*q*q^n + n*(q-r)*q^n*r := by grind
      _ ≤ r*(q*r^n) + (q-r)*q*q^n + n*(q-r)*q^n*q :=
        Nat.add_le_add_left b _
      _ = _ := by grind
#print axioms power_deficit

theorem cut_depth (m i : Nat) (h : i ≤ m) :
    min i (m-i) ≤ m/2 ∧ min (m/2) (m-m/2) = m/2 := by
  omega
#print axioms cut_depth

theorem pin_region (left pin right next t : Int)
    (hl : left < pin) (hr : pin < right)
    (hn : next = pin ∨ next = right - 1)
    (ht : pin ≤ t) (hu : t ≤ next) : left < t ∧ t < right := by
  omega
#print axioms pin_region

theorem cut_pair (q a b : Int) :
    q^2*(a^2+b^2) - q^2*(a-b)^2 = 2*q^2*a*b := by grind
#print axioms cut_pair

theorem force_exponents (k : Int) :
    (2*k+1)-(2*k-2) = 3 ∧ 4*k-(2*k-1)=2*k+1 := by omega
#print axioms force_exponents

-- If t represents the increment parameter, Q is the cost of the new field
-- and b its squared norm, this is the identity for the gain in (17).
theorem work_gain (Q b t : Int) :
    Q*(2*t*b-t^2*Q) + (Q*t-b)^2 = b^2 := by grind
#print axioms work_gain

-- x represents sqrt(2K); multiply the difference of costs by 2.
theorem margin (x r : Int) :
    4+5*x^2-(x^2+2*(1+x)^2) = 2*(1-x)^2 ∧
    3*(2*r-(x^2+2*(1+x)^2)) = 6*r-2-(3*x+2)^2 := by
  constructor <;> grind
#print axioms margin

theorem five : 20*(2*100+5*109-4*100) = 69*100 ∧
    69^2 < 3*40^2 := by decide
#print axioms five

-- Split weights and the derivative (-2xy, 2xy, sqrt(2)(x²-y²)).
theorem partition (x y : Int) :
    (x^2)^2+(y^2)^2+2*(x*y)^2=(x^2+y^2)^2 ∧
    (-2*x*y)^2+(2*x*y)^2+2*(x^2-y^2)^2=2*(x^2+y^2)^2 := by
  constructor <;> grind
#print axioms partition

theorem chord (a b c x y z : Int) :
    (a-x)^2+(b-y)^2+2*(c-z)^2 =
      (a^2+b^2+2*c^2)+(x^2+y^2+2*z^2)-2*(a*x+b*y+2*c*z) := by
  grind
#print axioms chord

theorem half_edges (k b : Nat) (h2 : 2*k < b) :
    b < 2*(b-k) := by omega
#print axioms half_edges

-- Cleared difference needed in the visibility step.
theorem visibility (y u v e : Int) :
    y^2*(1-e)^2 - (u+v*e)^2 =
    ((y-u)-(y+v)*e)*(y*(1-e)+(u+v*e)) := by grind
#print axioms visibility

end Strip
