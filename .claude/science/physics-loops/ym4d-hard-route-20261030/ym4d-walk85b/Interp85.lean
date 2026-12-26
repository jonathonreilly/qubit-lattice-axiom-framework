-- Row 2180 (gap-walk85b-fable). Closed natural-number inequalities only. No native_decide.

/-- (2090/10^4)^25 <= (1999/10^4)^17 * (2300/10^4)^8 : exponent theta = 17/25 interpolates to w = 0.2090. -/
theorem holderExp : 2090^25 ≤ 1999^17 * 2300^8 := by decide
#print axioms holderExp

/-- (2083/10^4)^10 <= (1999/10^4)^7 * (2300/10^4)^3 : exponent theta = 7/10 interpolates to w = 0.2083. -/
theorem holderExp7 : 2083^10 ≤ 1999^7 * 2300^3 := by decide
#print axioms holderExp7

/-- 48 (17/80)^6 (1 + 12a + (12a)^2) < a at a = 5/1000 : the twelve fundamental cube terms fit a price 5/1000. -/
theorem cubeRoom : 48 * 17^6 * (10000 + 600 + 36) * 1000 < 5 * 80^6 * 10000 := by decide
#print axioms cubeRoom

/-- 6 * 17 * 20 * 9889 = 2040 * (24 * 20^2 + 17^2) and 2062/10^4 < 2040/9889 < 23/100. -/
theorem rLoWindow : 6 * 17 * 20 * 9889 = 2040 * (24 * 20^2 + 17^2) ∧ 2062 * 9889 < 2040 * 10000 ∧ 2040 * 100 < 23 * 9889 := by decide
#print axioms rLoWindow

/-- (4 * 65^2) * (2063/10^4)^6 > (228/1000)^6 : at D = K/6 a piece weight delta <= 1/65 breaks the piece budget. -/
theorem pieceDensity : 228^6 * 10^24 < 4 * 65^2 * 2063^6 * 1000^6 := by decide
#print axioms pieceDensity

/-- 4 * (2063/10^4)^13 > (228/1000)^13 : at D >= K/13 the piece budget fails for every piece weight delta <= 1. -/
theorem pieceDensity1 : 228^13 * 10^52 < 4 * 2063^13 * 1000^13 := by decide
#print axioms pieceDensity1
