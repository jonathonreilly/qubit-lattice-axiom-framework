/-
Row 2595. Exact finite part of Theorem III.3-sharp (check.md, own additions).
Claim: S(D;(2D)^3) = s <= 1/200 gives S(D;(4D)^3) <= 8 s (1 + 18 s).
Chain of row 2431 (Theorem OF) at l = 2 s = 1/100, constant 11/20, units 10^-9 unless said:
  e0 = 55000, b1 = 20055000, e1 <= 221212, b2 <= 40331212, e2 <= 894634, b3 <= 81557058,
  y = b3/2 + (11/40) b3^2 <= 42608 * 10^-6, exp y <= 1 + y + 3 y^2/(2(3-y)) <= 1.0436 = 1 + 8 s + 144 s^2.
All the power series in s have non-negative coefficients, so the value at the end point s = 1/200 bounds
the coefficient of s^2 on the whole interval (hand step).
Core Lean, no native_decide, no sorry.
-/
namespace Sharp8
theorem e0 : 20*55000*1000000000 = 11*(10000000*10000000) := by decide
theorem b1 : 2*10000000 + 55000 = 20055000 := by decide
theorem e1 : 11*(20055000*20055000) <= 20*221212*1000000000 := by decide
theorem b2 : 4*10000000 + 2*55000 + 221212 = 40331212 := by decide
theorem e2 : 11*(40331212*40331212) <= 20*894634*1000000000 := by decide
theorem b3 : 8*10000000 + 4*55000 + 2*221212 + 894634 = 81557058 := by decide
theorem b3small : 12*81557058 < 1000000000 := by decide
theorem y : 20*81557058*1000000000 + 11*(81557058*81557058) <= 40*42608*1000000000000 := by decide
/-- 3 y^2 <= 2 (3-y) (0.0436 - y), units 10^-12 -/
theorem expy : 3*(42608*42608) <= 2*(3000000-42608)*(43600-42608) := by decide
/-- 1.0436 = 1 + 8/200 + 144/200^2 -/
theorem coef : 436*(200*200) = 10000*(8*200+144) := by decide
/-- (8 (1+18/200))^2 / 200 < 1: the climb is admissible and the squared map contracts at s = 1/200 -/
theorem contr : (8*218)*(8*218) < 200*(200*200) := by decide
end Sharp8
#print axioms Sharp8.e0
#print axioms Sharp8.b1
#print axioms Sharp8.e1
#print axioms Sharp8.b2
#print axioms Sharp8.e2
#print axioms Sharp8.b3
#print axioms Sharp8.b3small
#print axioms Sharp8.y
#print axioms Sharp8.expy
#print axioms Sharp8.coef
#print axioms Sharp8.contr
