import Ordinary

namespace WalkRepair2186.Dense
open E85Price WalkRepair2186.Ordinary
set_option maxRecDepth 100000
set_option maxHeartbeats 0

def x : Rat := 21/100
def rho : Rat := (2/3)*(1+(17/20 : Rat)^2/24)
def ratio (u eta : Rat) := x/(u*eta)
def price (u lambda : Rat) := lambda*ordinaryMass u (1/(1-25*u^2))
def u1 : Rat := 1986/10000
def lambda1 : Rat := 63/10
def eta1 : Rat := 999/1000
def h1 := ratio u1 eta1
def u2 : Rat := 1999/10000
def lambda2 : Rat := 26/10
def eta2 : Rat := 99905/100000
def h2 := ratio u2 eta2

theorem firstPrice : 0 < u1 ∧ 25*u1^2 < 1 ∧ 0 < price u1 lambda1 ∧
    2*price u1 lambda1 < 1 ∧ price u1 lambda1/(1-2*price u1 lambda1) < 11 ∧
    1 < h1 ∧ h1^32 < lambda1 ∧ h1^33*rho^5 < 1 ∧
    (1/eta1)^1000 > 271/100 ∧ (271/100 : Rat)^15 > 11*250000 := by decide +kernel
#print axioms firstPrice

theorem secondPrice : 0 < u2 ∧ 25*u2^2 < 1 ∧ 0 < price u2 lambda2 ∧
    2*price u2 lambda2 < 1 ∧ price u2 lambda2/(1-2*price u2 lambda2) < 9 ∧
    1 < h2 ∧ h2^19 < lambda2 ∧ h2^299*rho^40 < 1 ∧
    (1/eta2)^1000 > 2586/1000 ∧ (2586/1000 : Rat)^15 > 9*1000000/6 := by decide +kernel
#print axioms secondPrice

theorem covers : (19/2820 : Rat) + (299/40)*(2/15) > 1 ∧
    18 ≤ (32:Nat) ∧ (25/4 : Rat) ≤ 33/5 ∧
    (124/1000000 : Rat) <
      1/5000-(6*(23/100)+1/1000)/2^15-1/45000-11/1000000 := by decide +kernel
#print axioms covers

end WalkRepair2186.Dense
