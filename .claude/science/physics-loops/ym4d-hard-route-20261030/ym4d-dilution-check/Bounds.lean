import Init

set_option autoImplicit false
set_option maxRecDepth 10000
set_option maxHeartbeats 1500000

namespace DilutionBounds

-- These statements check finite rational comparisons used in the hand bounds
-- for rows 2144 and 2146, including the error allowances and the new budgets.
-- The analytic arguments, the geometry census, the cover bijection and the
-- diagnostic transfer iterations in check.py are outside these statements.
private def budget (k : Nat) : Rat := (4/5 : Rat)^(k-8)/256
private def r : Rat := 241/1000
private def u (n : Nat) : Rat :=
  if n = 1 then r else if n = 2 then 1/24 else 1/192
private def v (n : Nat) : Rat := if n = 1 then 22/10000 else 4/1000

-- The third term pays for the tail beginning at character three.
private def sum3 (term : Nat → Rat) : Rat := term 1 + term 2 + 2*term 3
private def major (j : Nat) : Rat := sum3 (fun (n : Nat) => ((n+1 : Nat) : Rat)^2 * (u n)^j)
private def delta (j : Nat) : Rat := sum3 (fun (n : Nat) =>
  ((n+1 : Nat) : Rat)^2 * (u n)^(j-1) * v n)
private def sq (j : Nat) (changed : Bool) : Rat := sum3 (fun (n : Nat) =>
  let t := if changed then u n + v n else u n
  ((n+1 : Nat) : Rat)^2 * ((u n)^(j-1)*t)^2)
private def moment (j : Nat) : Rat :=
  (1+major (6-j)) * max (sq j true) ((1005/1000 : Rat)*sq j false)
private def gamma : Rat := 3/256
private def eta : Rat := (1/250 : Rat)^2/(1-gamma)^2
private def rem (x : Rat) : Rat := x^2/(2*(1-x))
private def change (x dx : Rat) : Rat := x*dx/(1-x)

theorem cover_and_count :
    504 = 4*126 ∧ (2 : Nat)*4^4 < 5^4 ∧
    10*(2^8 : Rat)^4*(2^10)^4/256/2^126 = 10/2^62 ∧
    (10 : Rat)/2^62 < 255/81 ∧ (4 : Nat)*15*7 = 420 := by decide +kernel

theorem pressure_budget :
    (1 : Rat) + 16/225*(11/10)^3 < 11/10 ∧
    (1 : Rat) + 13/100*(13/10)^3 < 13/10 ∧
    (16/225 : Rat)/(13/100) < 11/20 ∧
    (16/15 : Rat)*(((11/10)^4-1)/12+(11/20)^8*((13/10)^4-1)) < 1/16 ∧
    (6 : Rat)*4^(1:Nat)/(16*4^9) < budget 36 := by decide +kernel

theorem changed_kernel :
    delta 3 < 6/10000 ∧ delta 4 < 16/100000 ∧
    delta 5 < 4/100000 ∧ delta 6 < 16/1000000 ∧
    major 3 + delta 3 + 1016/1000000 < 60/1000 ∧
    major 4 + delta 4 + 1016/1000000 < 15/1000 ∧
    moment 3 < 11/10000 ∧ moment 4 < 60/1000000 := by decide +kernel

theorem cumulant_remainders :
    (6/100 : Rat)^2*(11/10000) + 6*rem (36/1000000) +
      4*rem (175/1000000) + rem (485/1000000) < 42/10000000 ∧
    (15/1000 : Rat)*(60/1000000) + 3*rem (36/1000000) +
      rem (109/1000000) < 1/1000000 ∧
    6*change (36/1000000) (1/100000) + 4*change (175/1000000) (32/1000000) +
      change (485/1000000) (69/1000000) < 6/100000000 ∧
    (21/1000000000 : Rat) + 3*change (36/1000000) (1/100000) +
      change (109/1000000) (31/1000000) < 3/100000000 := by decide +kernel

theorem transfer_errors :
    6*r^4*(25/10000)*(4*r+25/10000) + 60/24^6 +
      r^6*(12*(13/100)^2+4*(6/100)^2)+7*r^8+28*(1/1000)^2 < 21/100000 ∧
    3*major 10 < 1/120000 ∧ eta/(1-eta)*(gamma+gamma^3) < 2/10000000 ∧
    (1/60 : Rat)*gamma^3 + 4*eta/(1-eta)*gamma^2 < 4/100000000 ∧
    2*eta/(1-eta)*gamma^2 < 5/1000000000 := by decide +kernel

theorem finite_ranks :
    (32/1000000 : Rat)+8*(2/10000000) < budget 14 ∧
    (16 : Rat)*44/10000000 < budget 15 ∧
    (21/100000 : Rat)+24/120000+32/1000000+8*(2/10000000)+16*(44/10000000)+
      420*(2/10000000)+24*(14/100000000) < budget 16 ∧
    (1920 : Rat)*3/100000000 + 384*4/1000000000 + 72*4/100000000 < budget 18 ∧
    (1152 : Rat)*154/1000000000 + 192*5/1000000000 < budget 19 := by decide +kernel

-- The last tests are the open ladder count, neck threshold, and the
-- tensor-log error bound for the top coefficient on the 24-site prism.
theorem high_ranks :
    (1 : Rat)+32/155*(3/2)^2 < 3/2 ∧
    (32/155 : Rat)*((3/2)^3/256+1/64) < 1/128 ∧
    (4/4^6 : Rat)+10/24^6 < 1/960 ∧
    (9 : Nat)*3^32*256*5^96 < 3000*30^17*4^96 ∧
    (1/30 : Rat) < (4/5)^4 ∧ (16/10000 : Rat) < 24*budget 24 := by decide +kernel

private def maxU : Rat := 12/1000
private def sumU : Rat := 102/100000
private def gramMajor : Rat :=
  (125/100000+sumU/(1-maxU))^2 +
    (sumU/(1-maxU)^2)^2/(2*(1-(maxU/(1-maxU))^2))

theorem prism_arithmetic :
    (5/2 : Rat)^3*r^8*6 + (11/10)*(6*r^4*(3/1000)+16*r^6*(2/100)) < 125/100000 ∧
    (11/10 : Rat)*((485/1000)*r^4+(30/100)*r^6) < 19/10000 ∧
    (19/10000 : Rat)*(141/10)+(5/10000)*10 < 32/1000 ∧
    ((19/10000 : Rat)*(141/10)+(5/10000)*10)^2 < sumU ∧
    256*gramMajor < 16/10000 := by decide +kernel

#print axioms high_ranks
#print axioms prism_arithmetic
#print axioms cover_and_count
#print axioms pressure_budget
#print axioms changed_kernel
#print axioms cumulant_remainders
#print axioms transfer_errors
#print axioms finite_ranks

end DilutionBounds
