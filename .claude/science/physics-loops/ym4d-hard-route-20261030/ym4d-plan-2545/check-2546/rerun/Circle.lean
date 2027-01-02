import Std

namespace Circle

-- Rational polynomial checks for the periodic Gaussian control.
-- l and r stand for z^(d-1) and z^(period-d-1).
theorem away (z l r : Rat) :
    (1+z^2)*(z*l+z*r)-z*(l+z^2*r)-z*(z^2*l+r) = 0 := by grind
#print axioms away

-- w stands for z^(period-1).
theorem source (z w : Rat) :
    (1+z^2)*(1+z*w)-2*z*(z+w) = (1-z^2)*(1-z*w) := by grind
#print axioms source

theorem limitingAllowance : 1 + (1 + 1^2) = (3 : Nat) := by decide +kernel
#print axioms limitingAllowance

-- Arbitrarily many rows, rational scalar summary of each tested row.
-- (response, norm cost), with the successive prediction norms entered separately.
structure Row where
  response : Rat
  cost : Rat
  nextNorm : Rat

def valid (t s : Rat) : List Row → Prop
  | [] => True
  | h :: l => 2*t*h.response ≤ s - h.nextNorm + t*t*h.cost ∧
              valid t h.nextNorm l

def finish (s : Rat) : List Row → Rat
  | [] => s
  | h :: l => finish h.nextNorm l

def totalR : List Row → Rat
  | [] => 0
  | h :: l => h.response + totalR l

def totalW : List Row → Rat
  | [] => 0
  | h :: l => h.cost + totalW l

theorem telescope (t s : Rat) (l : List Row) (h : valid t s l) :
    2*t*totalR l ≤ s - finish s l + t*t*totalW l := by
  induction l generalizing s with
  | nil => simp only [totalR, totalW, finish]; grind
  | cons x xs ih =>
    simp only [valid] at h
    have rest := ih x.nextNorm h.2
    simp only [finish, totalR, totalW]
    have first := h.1
    grind
#print axioms telescope

-- Cost times squared norm loss dominates squared total response,
-- whenever each of the one-step square inequalities holds for every scalar t.
theorem aggregate (s : Rat) (l : List Row) (hp : 0 < totalW l)
    (h : ∀ t : Rat, valid t s l) :
    (totalR l)^2 ≤ (s - finish s l)*totalW l := by
  have q := telescope (totalR l / totalW l) s l (h _)
  have p := Rat.mul_le_mul_of_nonneg_right q (Rat.le_of_lt hp)
  have e : totalR l / totalW l * totalW l = totalR l := Rat.div_mul_cancel (by grind)
  have left (u r w : Rat) : 2*u*r*w = 2*(u*w)*r := by grind
  have right (u w d : Rat) : (d+u*u*w)*w = d*w + (u*w)*(u*w) := by grind
  rw [left, right, e] at p
  clear q e h
  grind
#print axioms aggregate

end Circle
