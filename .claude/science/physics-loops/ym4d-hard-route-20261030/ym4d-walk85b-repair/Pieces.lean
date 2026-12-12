import Endpoint
namespace Repair2182.Pieces

set_option maxRecDepth 100000
set_option maxHeartbeats 0

def corner : Rat := 2366/10000
def piece : Rat := 2363/10000
def eta : Rat := 999/1000
def u : Rat := 19965/100000
def lambda : Rat := 15/8
def rho : Rat := 687/1000
def t0 : Rat := 1+(17/20 : Rat)^2/24
def H (x : Rat) := x/(u*eta)
def ordinary (v : Rat) := 2*(E85Price.sumI 2 29 (fun i =>
  E85Price.finite 0 i*v^(2*i)) + E85Price.paired 0 29*v^58/(1-25*v^2))

theorem cornerBudget :
    (corner/(6/25))^13 < 5/6 ∧ piece/(1-1/1000) ≤ corner ∧
    (6*corner+6*corner^2)/2000 < 1/1000 := by decide +kernel
#print axioms cornerBudget

theorem enlarged :
    0 < u ∧ 25*u^2 < 1 ∧ 2*lambda*ordinary u < 1 ∧
    lambda*ordinary u/(1-2*lambda*ordinary u) < 60 ∧
    lambda^89 ≥ (4 : Rat)^40 ∧
    (5 : Rat)^20*t0^40*rho^89 ≤ 1 ∧ (2/3 : Rat)*t0 ≤ rho := by decide +kernel
#print axioms enlarged

theorem sectors :
    (10019 : Nat)^4096 > 2000*10000^4096 ∧
    (1015 : Nat)^512 > 2000*1000^512 ∧
    H (21/100)^89*((21/100 : Rat)*(10019/10000)/(eta*piece))^40 < 1 ∧
    H (209/1000)^89*((209/1000 : Rat)*(1015/1000)/(eta*piece))^40 < 1 ∧
    H (21/100)^7 * rho < 1 ∧ H (209/1000)^8 * rho < 1 ∧
    (1/eta)^1000 > 27/10 ∧ (60+(1/1000 : Rat))/(27/10)^15 < 1/45000 := by
  decide +kernel
#print axioms sectors

theorem remainingAllowance :
    (19/1000000 : Rat) <
      1/5000 - (3+6*(23/100)+1/1000)/2^15 - 1/40000 - 1/45000 := by decide +kernel
#print axioms remainingAllowance

end Repair2182.Pieces
