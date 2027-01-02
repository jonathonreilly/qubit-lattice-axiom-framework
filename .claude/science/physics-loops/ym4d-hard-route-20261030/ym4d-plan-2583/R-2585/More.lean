import Std

namespace R2585More

-- The seam estimate: telescope successive integer differences.
theorem seam (a : Nat → Int) (c : Int)
    (step : ∀ k, a k - a (k+1) ≤ c) (n : Nat) :
    a 0 - a n ≤ n*c := by
  induction n with
  | zero => simp
  | succ n ih =>
    have he : ((n+1 : Nat) : Int) = (n : Int)+1 := by omega
    rw [he, Int.add_mul, Int.one_mul]
    have hs := step n
    omega
#print axioms seam

-- Wick cancellation of the two endpoint polynomials after shifting the mean.
theorem wick_zero (x y : Int) :
    y*x-x*x-y*y+x*y = -(x-y)^2 := by
  grind
#print axioms wick_zero

-- Product derivatives at all orders, with denominator cleared.
theorem multin (b : Nat) (L : Nat) :
    (b+4)^(L+1) = b*(b+4)^L+4*(b+4)^L := by
  rw [Nat.pow_succ]
  grind
#print axioms multin

-- 2 sqrt(2 L (r-1)*3/(2 beta)) <= 1/4 when 192 L (r-1) <= beta.
theorem tube (L r beta : Nat) (h : 192*L*r ≤ beta) :
    16*(4*(2*L*r*3)) ≤ 2*beta := by
  have he : 16*(4*(2*L*r*3)) = 2*(192*L*r) := by grind
  rw [he]
  exact Nat.mul_le_mul_left _ h
#print axioms tube

-- Support for the polynomial resampling filter. n = D/16 and l = D/8.
theorem filter_length (D : Nat) (h : 16 ≤ D) :
    D/8 + 4*(D/16-1) + 2 ≤ D/2 := by omega
#print axioms filter_length

-- Count all free edges, then subtract a spanning tree.
theorem free_edges (r : Int) :
    4*(r-1)*r^3-(r^4-1) = 3*r^4-4*r^3+1 := by
  grind
#print axioms free_edges

-- Cubes and tori on the same vertex set.
theorem wrap_rank (r : Int) :
    (4*r^4-r^4+1)-(3*r^4-4*r^3+1)=4*r^3 := by
  grind
#print axioms wrap_rank

-- Three color directions per independent edge, with the error retained.
theorem leading (e : Int) :
    2*(9-e)^2 - (9-3*e)*(18+e) = 9*e+5*e^2 := by
  grind
#print axioms leading

-- X^2 H - 2 X H on one real coordinate,  X F = b F + c, X^2 F = b^2 F + d.
theorem second (f b c d : Int) :
    (b*f+c)^2+f*(b^2*f+d)-2*f*(b*f+c) =
    2*(b^2-b)*f^2 + (2*b-2)*f*c + c^2 + f*d := by
  grind
#print axioms second

-- The short-interval coefficient in the integrated estimate.
theorem interval_id (a b : Int) :
    b^2-a^2=(b-a)*(a+b) := by
  grind
#print axioms interval_id

end R2585More
