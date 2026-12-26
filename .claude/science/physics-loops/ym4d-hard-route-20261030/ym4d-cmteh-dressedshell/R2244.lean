/-
Row 2244: exact rational arithmetic used in the obstruction (denominators cleared,
stated over Nat). Each statement is checked by `decide`; no native_decide, no sorry.

T1  integral of t(1-6t)(1-4t) over [0,1/6] equals 1/324:
    antiderivative t^2/2 - 10 t^3/3 + 6 t^4 at 1/6 is (18 - 20 + 6)/1296 = 4/1296.
T2  4 * 324 = 1296.
T3  KP margin: with e^{1/50} <= 50/49, (1/98)/(47/49) = 1/94  (49*94 = 98*47), and 1/94 <= 1/50.
T4  constant C_4: exponent 4/50 + 4/94 + 3/3300 <= 1235/10000 (cleared over 50*94*3300*10000),
    and 1/(1 - 0.1235) <= 1.141, i.e. 8765 * 1141 >= 10^7.
T5  final comparison: (14/891) / (8 * 1.141) > 2/3300, i.e. 14*3300*1141 > 2*891*9128... stated
    with 8*1.141 = 9.128 = 9128/1000: 14*3300*1000 > 2*891*9128.
T6  kappa lower bound 8/324 = 2/81, and (7/11)*(2/81) = 14/891.
-/

theorem T1 : 18 + 6 = 20 + 4 := by decide
theorem T2 : 4 * 324 = 1296 := by decide
theorem T3a : 49 * 94 = 98 * 47 := by decide
theorem T3b : 50 ≤ 94 := by decide
-- 4/50 + 4/94 + 3/3300 <= 1235/10000, common denominator 50*94*3300*10000
theorem T4a :
    4 * (94 * 3300 * 10000) + 4 * (50 * 3300 * 10000) + 3 * (50 * 94 * 10000)
      ≤ 1235 * (50 * 94 * 3300) := by decide
theorem T4b : 10000000 ≤ 8765 * 1141 := by decide
theorem T5 : 2 * 891 * 9128 < 14 * 3300 * 1000 := by decide
theorem T6a : 8 * 81 = 2 * 324 := by decide
theorem T6b : 7 * 2 * 891 = 14 * (11 * 81) := by decide

#print axioms T1
#print axioms T2
#print axioms T3a
#print axioms T3b
#print axioms T4a
#print axioms T4b
#print axioms T5
#print axioms T6a
#print axioms T6b
