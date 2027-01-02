import Std

/- Constants in the causal lift, scale cuts and power bookkeeping.
   All quantities below are dimensionless. This file has no QFT axioms. -/
namespace Window2524

theorem tipClearance :
    (2 : Rat) + 2 * (1/8) ≤ 9/4 ∧
    (9 : Rat)/4 < 5/2 ∧ (9 : Rat)/4 < 3 ∧
    (15 : Rat)/2 < 31/4 ∧ (31 : Rat)/4 ≤ 8 - 1/8 := by
  decide +kernel
#print axioms tipClearance

theorem causalBalls :
    (20 : Rat)^2 + 4^2 < (3 - (5/2 - 20) : Rat)^2 ∧
    (4 : Rat) < 15/2 - 3 ∧ (3 : Rat) + 1/2 < 4 := by
  decide +kernel
#print axioms causalBalls

theorem halfWindow : (8 : Rat) * (1/16) = 1/2 := by
  decide +kernel
#print axioms halfWindow

theorem curlScales :
    2*5 = (10 : Nat) ∧ 3*5 = (15 : Nat) ∧ 4+2-1 = (5 : Nat) ∧
    3+4-1 = (6 : Nat) ∧ 6+2+2 = (10 : Nat) := by
  decide +kernel
#print axioms curlScales

theorem exponentLoss (n : Int) :
    5*(2*n-1)+(n+1)-15*n = -(4*n+4) := by
  omega
#print axioms exponentLoss

theorem intervalStep (u : Nat) (hu : 1 ≤ u) :
    (8*u+1)*(2*u+1) ≤ 16*u*(u+1) := by
  simp only [Nat.mul_add, Nat.add_mul, Nat.one_mul, Nat.mul_one, ← Nat.mul_assoc]
  have hx : 8*u*2=16*u := by omega
  rw [hx]
  omega
#print axioms intervalStep

theorem cutoffMargin (h : Nat) :
    4*h+1+1 < 4*h+4 ∧ 4*h+2 < 4*h+3 ∧ 4*h+3 < 4*(h+1) := by
  omega
#print axioms cutoffMargin

theorem tailChoice (m h k : Nat) :
    k < k+m+2*h+1 ∧ m+2*h < k+m+2*h+1 := by
  omega
#print axioms tailChoice

theorem derivativeBudget (j m n : Nat) :
    (m+15+n+1)*j ≥ n*j + m*j + 15*j := by
  simp only [Nat.add_mul, Nat.one_mul]
  omega
#print axioms derivativeBudget

/- Encode a directed coordinate two-form by its ordered pair of digits
   and its orientation. The inputs to triple are signed coordinate axes. -/
private def blade (i j : Int) : Int :=
  let k : Int := if i.natAbs < j.natAbs then
      Int.ofNat (10*i.natAbs + j.natAbs)
    else -(Int.ofNat (10*j.natAbs + i.natAbs))
  if i*j < 0 then -k else k

private def triple (x y z : Int) : Int × Int × Int :=
  (blade y z, blade x y, blade x z)

theorem adjointAxes : triple 2 1 (-3) = (-13,-12,-23) := by
  decide +kernel
#print axioms adjointAxes

theorem swapAxes : triple (-1) 3 2 = (-23,-13,-12) := by
  decide +kernel
#print axioms swapAxes

theorem logRadius : (1 : Rat) / (1 - 1/4) < 2 := by
  decide +kernel
#print axioms logRadius

theorem shellInterior :
    (1/2 : Rat)^2 + (1/2 : Rat)^2 < 1 ∧ (1/4 : Rat) < 1/2 := by
  decide +kernel
#print axioms shellInterior

theorem jointTests :
    2*4 = (8 : Nat) ∧ 8 < (2*5 : Nat) ∧
    2*(5+5) = (20 : Nat) ∧ (4 : Nat) < 6 := by
  decide +kernel
#print axioms jointTests

theorem radiusBudget :
    (1 : Rat) + 1/2/4 < 3/2 ∧
    (1 : Rat)/4 + 1/4 = 1/2 ∧ (1 : Rat)/2 < 1 ∧
    (1 : Rat)/2 * 2^2 ≥ 1 := by
  decide +kernel
#print axioms radiusBudget

end Window2524
