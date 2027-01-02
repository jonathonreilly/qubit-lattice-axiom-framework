import Std
namespace Readings

-- Maxwell. Time axis last, diagonal shear (-1,1,0,0).
-- At the time axis Hessian of the Green kernel times 4*pi^2.
def delta (i j : Nat) : Int := if i = j then 1 else 0
def h (i j : Nat) := -2*delta i j + 8*delta i 4*delta j 4
def faces : List (Nat × Nat) := [(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)]
def kernel (p q : Nat × Nat) :=
  delta q.1 p.2 * h p.1 q.2 - delta q.2 p.2 * h p.1 q.1 -
  delta q.1 p.1 * h p.2 q.2 + delta q.2 p.1 * h p.2 q.1
theorem at_time :
    (faces.all fun p => faces.all fun q =>
      kernel p q == if p = q then (if p.2 = 4 then -4 else 4) else 0) = true := by
  decide +kernel
#print axioms at_time

def incident (a : Nat) (p : Nat × Nat) := delta a p.1 + delta a p.2
def diagFace (a b : Nat) (p : Nat × Nat) := incident b p - incident a p
theorem face_norms :
    ([1,2,3,4].all fun a => [1,2,3,4].all fun b =>
      ((faces.map fun p => 2*(diagFace a b p)^2).sum == if a = b then 0 else 8)) = true := by
  decide +kernel
#print axioms face_norms

theorem face_incidence :
    ([1,2,3,4].all fun i =>
     (faces.map fun p => incident i p * diagFace 1 2 p).sum ==
       2*(delta i 2 - delta i 1)) = true := by decide +kernel
#print axioms face_incidence

-- tr(A S A S) using the first two coordinates only.
theorem angular (u v : Int) :
    (1-2*u^2)^2+(1-2*v^2)^2-2*(2*u*v)^2 =
       2-4*(u^2+v^2)+4*(u^2-v^2)^2 := by grind
#print axioms angular

-- Clear denominator 80. First moment 1/8. Second ones 3/80 and 1/80.
theorem angular_average :
   (8*10 : Int) = 80 ∧ (2*80 - 4*(10+10) + 4*(3+3-2*1) : Int)*5 = 6*80 := by
  decide +kernel
#print axioms angular_average

-- 3g=d. s=x+g. Then 6(K+c*d) = (3+18c)*g-s.
theorem cut (g x c : Int) :
    2*g - x + 6*c*(3*g) = (3+18*c)*g - (x+g) := by grind
#print axioms cut

theorem norm_sum (a b c : Int) :
    3*(a^2+b^2+c^2)-(a+b+c)^2 = (a-b)^2+(a-c)^2+(b-c)^2 := by grind
#print axioms norm_sum

theorem event_margin (k m p : Int) (hi : m ≤ k + p) (lo : m ≥ 2*k) : k ≤ p := by omega
#print axioms event_margin

-- A d-dimensional point decay t^(-2d) integrated over d-1 spatial axes.
theorem dimension_counts : 8-3=5 ∧ 10-4=6 ∧ 2+3=5 ∧ 2+4=6 := by decide +kernel
#print axioms dimension_counts

end Readings
