import Init

/- Independent scalar checks for the written audit. The Rat expressions are
   exact. Integer polynomial identities with variables are coefficient checks
   after clearing denominators. There is no input from any other row. -/
namespace Row2509

theorem thermalUnits :
    2^3 = 8 ∧ 2^4 = 16 ∧ (2:Rat) - 1/2^3 = 15/8 ∧
    (2:Rat) - 2^2/2^3 = 3/2 ∧ 2 * 3 = 6 ∧ 11 * (2*2^2) = 88 := by decide +kernel
#print axioms thermalUnits

theorem diffusion :
    (1:Rat)/4 + 1/4 = 1/2 ∧ 1*(1+2) = 3 ∧
    4*3 = 12 ∧ 2*(4*3) = 24 ∧
    (1:Rat)/2 * 2 * (1/2)^2 = 1/4 ∧
    (1:Rat)/2 * 2 = 1 ∧ (1:Rat)/2 * 2 * (1/2) = 1/2 := by decide +kernel
#print axioms diffusion

-- The K-truncation changes the squared-kernel law, not the trace.
theorem productTail (t : Int) : t * (4 - 3*t) = 4*t - 3*t^2 := by grind
#print axioms productTail

theorem halfMean (r s : Int) :
    (r+s)^2 - 4*r*s = (r-s)^2 ∧
    (r^2+s^2)*(r*s) - 2*r^2*s^2 = r*s*(r-s)^2 := by grind
#print axioms halfMean

theorem pythagorasFactors :
    (1:Rat)/2^2 * 2 = 1/2 ∧
    (1:Rat)/2 * 2 * 2 = 2 ∧
    (1:Rat)/2 * (1:Rat)/2 = 1/4 ∧
    (4:Rat) * (1/2) * (1-1/2) = 1 := by decide +kernel
#print axioms pythagorasFactors

-- In units tau^1/2, the displayed conditional lower bound has exponent 4.
theorem filterSeparation :
    2*2 < 2*(3+1) ∧ 2*2 < (3+1)+1 ∧ (1:Rat)/2 + 1 > 1 := by decide +kernel
#print axioms filterSeparation

theorem reflectedFaces :
    2^(4-2) = 4 ∧ (2^(4-2))^2 = 16 ∧
    (4:Rat)*2/4 = 2 ∧ (2:Int) - (-2) = 4 ∧
    (4:Rat)^2/4^2 = 1 := by decide +kernel
#print axioms reflectedFaces

theorem transferCosts :
    (1:Rat)/2 - 3/8 = 1/8 ∧ 1 - (1:Rat)/4*2 = 1/2 ∧
    (8:Rat)/3 / 2 = 4/3 ∧ (3:Rat)*(4/3-1)/2 = 1/2 ∧
    (3:Rat)/2 + 3 = 9/2 ∧ (1:Rat)/10 / 2 = 1/20 ∧
    (1:Rat)/2 - (9/2)/10 = 1/20 ∧
    (1:Rat) - (9/2)/5 = 1/10 := by decide +kernel
#print axioms transferCosts

theorem entropyEndpoint :
    (1:Rat)/3 + (2/3)/4 = 1/2 ∧
    (1:Rat)/64 /4 /3 = 1/768 ∧
    (16:Rat)/64 - 1 < -(1/128) ∧
    (20:Rat)/64 - 1/2 < -(1/256) ∧
    (24:Rat)/64 - 3/2 < -1-1/768 ∧
    (2:Rat)/768 > 1/512 ∧
    (2:Rat) + 1/512/2 - (2+1/512) = -1/1024 := by decide +kernel
#print axioms entropyEndpoint

theorem shellAndMargins :
    2*40 < 100 ∧ 2*10 < 40 ∧ 2*3 + 2 < 10 ∧
    (3:Rat)/4 + 1/2 - 1 = 1/4 ∧
    (1:Rat) - 3/4 = 1/4 ∧
    (2:Rat)*(1/2) = 1 ∧
    (4:Rat)/8 = 1/2 ∧ (1:Rat)/8/2 = 1/16 ∧
    (1:Rat)/64 < 1/16 ∧ (1:Rat)/2/4 = 1/8 := by decide +kernel
#print axioms shellAndMargins

theorem shellRatio (c f g b : Int) :
    (f - b) * (1+c) - c*(g-b) = f - c*(g-f) - b := by grind
#print axioms shellRatio

theorem gramShift (s z : Int) :
    (s+z)^2-2*s*z = s^2+z^2 ∧ (s-z)^2+2*s*z = s^2+z^2 := by grind
#print axioms gramShift

theorem strips :
    4 * (1/2:Rat)^2 = 1 ∧ 2*4 = 8 ∧
    (1/2:Rat)^2 - (1/2)^2/2 = 1/8 ∧
    (2:Rat)/32/64 = 1/1024 ∧
    (1:Rat)/2 + 1/32 - (7/4)/2 = -(11/32) ∧
    (2:Rat) - 7/4 = 1/4 := by decide +kernel
#print axioms strips

theorem curlErrors :
    (10:Rat) + 2/32 - 32 < -(11/32) ∧
    (-11:Rat)/32 + 1/32 < -(1/4) ∧
    (20:Rat) + 3/32 - 32 < -(1/4) ∧
    (8:Rat) + 3/32 - 32 < -(1/4) ∧
    (5:Rat) + 1/2 + 8 - 1/32 + 1/32 < 16 ∧
    (2:Rat)/64/4 = 1/128 := by decide +kernel
#print axioms curlErrors

theorem predictiveWindow :
    (1:Rat)/256 - 1/64/2 = -(1/256) ∧
    2*16+4 = 36 ∧ (36:Rat)/64 - 1 = -(7/16) ∧
    (2:Rat) + 1/256 - 20 < -(1/256) ∧
    (2:Rat) - (2+1/256) = -(1/256) ∧
    (1:Rat)/2 - 2/8 = 1/4 ∧
    (1:Rat)/2 - (9/2)/10 = 1/20 := by decide +kernel
#print axioms predictiveWindow

theorem rankBudget (x y : Int) (hx : 0 ≤ x) :
    4*(2*x)+2*x - 12*(x+y) ≤ -12*y := by omega
#print axioms rankBudget

theorem parityGain (k : Int) :
    2*(2*k+2)=4*k+4 ∧ 3*k - 3*(k+1) = -3 := by omega
#print axioms parityGain

theorem contourCounts :
    6*4 = 24 ∧ 2^4 = 16 ∧ 2^3 > 3 ∧ 2^2 > 2 ∧ 2^1 > 1 ∧
    3^4 - 1 = 80 ∧ 80^2 = 6400 ∧
    (6:Rat)/24 = 1/4 ∧ (3:Rat)/2 /8 = 3/16 ∧
    (3:Rat)*3/2/24 = 3/16 ∧ (3:Rat)/2 * 24 = 36 := by decide +kernel
#print axioms contourCounts

theorem binaryWeights (r : Int) :
    (1+r)^2 - (1-r)^2 = 4*r ∧ (1+r)^2 + (1-r)^2 = 2*(1+r^2) := by grind
#print axioms binaryWeights

theorem labelRates :
    (3:Int) - 2*1 > 0 ∧ (2:Int)-4 < 0 ∧ (1:Int)-8 < -4 ∧
    (1:Rat)/2 - 2 = -(3/2) ∧ (1:Rat)/4 * 2 = 1/2 ∧
    (3:Int) - 2*4 = -5 := by decide +kernel
#print axioms labelRates

end Row2509
