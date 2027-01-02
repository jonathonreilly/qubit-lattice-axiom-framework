import Init

namespace EffKP.Price

-- Same rationals as row 2186, Price.lean and Windows.lean.
-- Its tables and its theorems about U, P and the Bessel price are reused.
def beta : Rat := 816009490 / 1000000000
def x : Rat := 20065024 / 100000000
def c : Rat := 45458565 / 10000000000
def t0 : Rat := 1 + beta^2 / 24
def rho : Rat := 2*t0/3
def h : Rat := 4*((beta/4)/t0)^6
def f : Rat := 4*x^6
def ws : Rat := h + rho*f
def wu : Rat := h + f
def Y : Rat := (2+7*(1+rho)/10)*c - 49*ws/10 - 77*wu/20
def t : Rat := 1 - (26315/1000000)/(1607/1000 + 1/(1-rho))
def hi (v : Rat) : Rat := v/(4 + v^2/(6 + v^2/8))

-- Six extra faces and at most twelve extra links per covering cube.
theorem padding : 0 < Y ∧ Y < 1 ∧ 0 < rho ∧ rho < 1 ∧ 4*t0 < 8 ∧
    6*Y + 144*wu + c < 1 := by decide +kernel
#print axioms padding

-- Combined with the positive-term formula for P, these give 1-2U > 1/11.
theorem residual : 0 < 4*x^4 - 32*x^6 ∧ 1/500 < 32*x^6 ∧
    c + 40*x^8 + 3728*x^12 < 1/100 := by decide +kernel
#print axioms residual

def v7 : Rat := 87/500
def v8 : Rat := 197/1000

theorem openFugacities : hi (7/10) < v7*(1-Y) ∧
    hi (4/5) < v8*(1-Y) ∧ 0 < v7 ∧ v7 < v8 ∧ 5*v8 < 1 ∧ v8 < x := by
  decide +kernel
#print axioms openFugacities

theorem shortArms :
    48*v7/(1-5*v7) ≤ 65 ∧ 48*v7/(1-5*v7)^2 ≤ 500 ∧
    48*v8/(1-5*v8) ≤ 631 ∧ 48*v8/(1-5*v8)^2 ≤ 42100 := by decide +kernel
#print axioms shortArms

theorem endpointArms : 0 < t ∧ t < 1 ∧ 48*x < 12*t^20 ∧
    5*x*t < 499/500 ∧ (12 : Rat)/(1-499/500) = 6000 ∧
    (12 : Rat)/(1-499/500)^2 = 3000000 := by decide +kernel
#print axioms endpointArms

theorem mixedAllowance : (1/11 : Rat) - 1/10^14 > 1/32 ∧
    (32 : Rat)^2/10^14 < 1/10^10 ∧ 1/10^10 < rho/10^9 ∧
    (1/10^10 : Rat) < 1/10^9 := by decide +kernel
#print axioms mixedAllowance

theorem carrierCounts : (4 : Nat)*3/2 = 6 ∧ 4+6 = 10 ∧
    2*4 = 8 ∧ 4*6 = 24 ∧ 4*(8+24) = 128 ∧ (2 : Nat)^4 = 16 ∧
    3*4 = 12 ∧ 12*12 = 144 := by decide +kernel
#print axioms carrierCounts

theorem examples : (128 : Nat)^2 = 16384 ∧ 16*10*2*4 = 1280 ∧
    2*16384 < (2 : Nat)^100 ∧
    4*1280*(1+4*3000000)*10^14 < (2 : Nat)^100 ∧
    2*16384 < (2 : Nat)^99 ∧
    12*1280*(1+4*3000000)*10^14 < (2 : Nat)^99 ∧
    4*(65+2)+100 = 368 ∧ 4*(631+2)+100 = 2632 ∧
    4*(6000+2)+100 = 24108 := by decide +kernel
#print axioms examples

end EffKP.Price
