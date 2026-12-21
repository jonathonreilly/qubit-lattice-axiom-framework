import Std

/- Algebra and finite budgets only. No axiom for a field theory. -/
namespace Dip2528

theorem restTests :
    (2 : Rat)*2*(1/2)^2 = 1 ∧
    (1/4 : Rat) < 1/2 ∧ (1/2 : Rat)^2+(1/2)^2 < 1 ∧
    (4 : Nat)+3-1 = 6 ∧ 6+2+2 = (10 : Nat) ∧ 6+2 = (8 : Nat) := by
  decide +kernel
#print axioms restTests

theorem powers :
    (2 : Nat)+3=5 ∧ 3*5= (15 : Nat) ∧ 15-5=(10 : Nat) ∧
    2*(4+1)=(10 : Nat) ∧ 2*(5+1)=(12 : Nat) := by
  decide +kernel
#print axioms powers

-- x and y in common additive units for log scales, z = log x.
theorem omittedEnergy (x y z t : Int) (h : 3*y = 4*(x+3*z))
    (ht : t ≥ x+3*z) :
    4*x + 8*z - 3*y = -4*z ∧ 4*t - 3*y ≥ 0 := by
  omega
#print axioms omittedEnergy

theorem sparseDip (j : Nat) :
    2*j < 3*j+1 ∧ 3*j+1 ≤ 4*j+1 ∧
    (j+1)^3-j^3 ≥ j+1 := by
  simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul, Nat.add_mul, Nat.mul_add,
    Nat.mul_one]
  omega
#print axioms sparseDip

-- q is the square of the ratio of imaginary parts, t,u,e are squares.
theorem contourIdentity (t u e q : Int) :
    (1-q)*(t+u+e*q)-u = t-q*(t+u-e+e*q) := by
  grind
#print axioms contourIdentity

theorem contourBudget (t u e q : Int) (ht : 0 ≤ t) (hu : 1 ≤ u)
    (he : 0 ≤ e) (hle : e ≤ 1+t) (hq : q ≤ 1) :
    t+u+e*q ≤ 2*(1+t)*u := by
  have a := Int.mul_le_mul_of_nonneg_left hq he
  have b := Int.mul_le_mul_of_nonneg_left hu ht
  grind
#print axioms contourBudget

theorem contourSlack :
    (1 : Rat)/8 ≤ 1/(2*2) ∧ (1 : Rat)/2 < 1 ∧ 1/(1-1/4 : Rat) < 2 := by
  decide +kernel
#print axioms contourSlack

theorem shellClearance (l : Int) (hl : 1 ≤ l) :
    4*l-2-1 ≥ l ∧ 4*l+3 < 4*(l+1) := by
  omega
#print axioms shellClearance

theorem boxBudgets :
    (1 : Rat)+1/2+1/8 = 13/8 ∧ (13 : Rat)/8 < 7/4 ∧
    (7 : Rat)/4 < 2 ∧ (1 : Rat)/2 - 1/8/2 > 1/3 ∧
    (1 : Rat)/4-1/8/4 > 0 ∧ (1 : Rat)+1/8/4 < 3/2 := by
  decide +kernel
#print axioms boxBudgets

theorem boostCoordinates (z t x : Int) :
    ((t+x)+z*z*(t-x))^2-((t+x)-z*z*(t-x))^2 =
    4*z*z*(t^2-x^2) := by
  grind
#print axioms boostCoordinates

theorem boostDegrees :
    3*3 = (9 : Nat) ∧ 2*9+1=(19 : Nat) ∧ 3*2*1=(6 : Nat) := by
  decide +kernel
#print axioms boostDegrees

theorem interpolationNodes :
    (List.range 19 |>.map (fun i => 19+i)).Nodup ∧
    (List.range 19 |>.all (fun i => (19+i ≤ 2*19))) = true := by
  decide +kernel
#print axioms interpolationNodes

theorem iterationIndices (n l : Nat) (h : l ≤ n) :
    n+1-(n-l)=l+1 ∧ n+1 ≤ (l+1)*(n-l+1) := by
  rw [Nat.add_mul, Nat.one_mul, Nat.mul_add, Nat.mul_one]
  omega
#print axioms iterationIndices

theorem powerMargin (m : Nat) (h : 0 < m) : m < 2*m := by
  omega
#print axioms powerMargin

theorem windowCross (x y z : Int) :
    (x-y)-(z-y)=x-z := by
  omega
#print axioms windowCross

-- Quaternion multiplication preserves products of squared lengths.
private def sq (a b c d : Int) := a*a+b*b+c*c+d*d
theorem quat (a b c d w x y z : Int) :
    sq (a*w-b*x-c*y-d*z) (a*x+b*w+c*z-d*y)
       (a*y-b*z+c*w+d*x) (a*z+b*y-c*x+d*w) =
    sq a b c d * sq w x y z := by
  unfold sq
  grind
#print axioms quat

theorem wilsonCounts :
    (2 : Nat)*(4-1)=6 ∧ 3+1 = (4 : Nat) ∧ 3 < (4 : Nat) ∧
    (2 : Nat)*2=4 ∧ 6*2=(12 : Nat) := by
  decide +kernel
#print axioms wilsonCounts

theorem binaryCleared (d c : Int) :
    (2+d)*(2-d)=4-d*d ∧
    (2-d)*c^2 + (2+d)*c^2 = 4*c^2 := by
  constructor <;> grind
#print axioms binaryCleared

theorem probeMean :
    (8 : Rat) * (1/2) * (1/4) = 1 ∧
    ((1 : Rat) - 1/2)/2 = 1/4 ∧ ((1 : Rat)+1/2)/2 = 3/4 ∧
    (4 : Nat) - 1^2 = 3 := by
  decide +kernel
#print axioms probeMean

theorem doubling :
    (2 : Nat)^6 = 64 ∧ 2^10 = (1024 : Nat) ∧
    (1 : Rat)-1/2^6 = 63/64 ∧
    (1 : Rat)-1/2^10 = 1023/1024 ∧
    (63 : Rat)/64 < 1023/1024 ∧ (2 : Rat)^10/2^6=16 ∧
    (10 : Nat)-8=2 ∧ 10-6-4=(0 : Nat) := by
  decide +kernel
#print axioms doubling

theorem maxwellCross (a b : Int) :
    -(a+b)^2+(a-b)^2= -4*a*b := by
  grind
#print axioms maxwellCross

end Dip2528
