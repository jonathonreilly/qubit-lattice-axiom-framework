import Std
namespace Bounds

-- Pairwise slack in the two spectral symmetrizations.
theorem pairSlack (x y t : Rat) :
    (x^2 + y^2)*t^2 - 2*(x*y*t^2) = ((x-y)*t)^2 := by grind
#print axioms pairSlack

-- Sum over any finite list of (left power, right power, squared entry).
structure Entry where
  x : Rat
  y : Rat
  a : Rat

def bil (l : List Entry) : Rat := (l.map (fun z => z.x * z.y * z.a)).sum
def sq (l : List Entry) : Rat := (l.map (fun z => (z.x^2+z.y^2)*z.a)).sum
def remSq (l : List Entry) : Rat := (l.map (fun z => (z.x-z.y)^2*z.a)).sum

theorem paired (l : List Entry) :
    sq l - 2*bil l = remSq l := by
  induction l with
  | nil => simp [sq, bil, remSq] <;> decide +kernel
  | cons z l ih =>
    simp only [sq, bil, remSq, List.map_cons, List.sum_cons] at *
    grind
#print axioms paired

-- A finite collection of weighted square inequalities as used in (S11).
structure Row where
  x : Rat
  y : Rat
  z : Rat

def tot (f : Row → Rat) (l : List Row) : Rat := (l.map f).sum

theorem sumTest (l : List Row) (t : Rat)
    (h : ∀ r ∈ l, 2*t*r.x ≤ r.y + t^2*r.z) :
    2*t*tot Row.x l ≤ tot Row.y l + t^2*tot Row.z l := by
  induction l with
  | nil => simp [tot] <;> decide +kernel
  | cons a l ih =>
    have h1 := h a (by simp)
    have h2 := ih (fun r hr => h r (by simp [hr]))
    simp only [tot, List.map_cons, List.sum_cons] at *
    simp only [Rat.mul_add]
    grind
#print axioms sumTest

theorem price (l : List Row)
    (h : ∀ t : Rat, ∀ r ∈ l, 2*t*r.x ≤ r.y + t^2*r.z)
    (hp : 0 < tot Row.z l) :
    (tot Row.x l)^2 ≤ tot Row.y l * tot Row.z l := by
  let t := tot Row.x l / tot Row.z l
  have ht : t * tot Row.z l = tot Row.x l :=
    Rat.div_mul_cancel (Rat.ne_of_gt hp)
  have hb := sumTest l t (h t)
  rw [show 2*t*tot Row.x l = 2*(t^2*tot Row.z l) by rw [← ht]; grind] at hb
  have h' : t^2 * tot Row.z l ≤ tot Row.y l := by grind
  have h'' := Rat.mul_le_mul_of_nonneg_right h' (Rat.le_of_lt hp)
  rw [← ht]
  grind
#print axioms price

theorem angleSlack (r z c d : Rat) (hr : r^2+z^2 = 1) (hc : c^2+d^2 = 1) :
    2*(r + 1 - c^2 - (r*c+z*d)^2) =
      r*((r-(c^2-d^2))^2 + (z-2*c*d)^2) := by grind
#print axioms angleSlack

-- Cleared denominators for the spin control, variables a and b
-- are the shorter and longer empty eigenvalues.
theorem flipLoss (a b : Rat) :
    2*(1-b^2)*(1+a*b) -
      ((1+b)^3*(1-a)+(1-b)^3*(1+a)) = 8*b*(a-b) := by grind
#print axioms flipLoss

theorem spinProduct (r s : Rat) :
    (1+r)*(1+s) + (1-r)*(1-s) = 2*(1+r*s) ∧
    (1+r)*(1-s) + (1-r)*(1+s) = 2*(1-r*s) := by constructor <;> grind
#print axioms spinProduct

theorem zeroMean (r : Rat) :
    (1+r)*(1-r) + (1-r)*(1+r) = 2*(1-r^2) := by grind
#print axioms zeroMean

end Bounds
