/-! Row 2326: exact integer facts used in the uniform collar-envelope bound.
Every real inequality is reduced by hand to the Nat statement shown. -/

def fct : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fct n

/-- terms of 11! * 1000^11 * x^n/n! with x = 1262/1000 -/
def term (n : Nat) : Nat := 1262 ^ n * 1000 ^ (11 - n) * (fct 11 / fct n)

def evenSum : Nat := (List.range 12).foldl (fun a n => if n % 2 == 0 then a + term n else a) 0
def oddSum  : Nat := (List.range 12).foldl (fun a n => if n % 2 == 1 then a + term n else a) 0

namespace Collar2326

-- (A) e^{-1.262} >= sum_{n<=11} (-1.262)^n/n! >= 5/18, hence e^{1.262} <= 18/5
theorem expNeg : 18 * evenSum ≥ 18 * oddSum + 5 * fct 11 * 1000 ^ 11 := by decide
-- fct n divides fct 11 exactly for n <= 11 (so the integer division above is exact)
theorem divExact : (List.range 12).all (fun n => fct 11 % fct n == 0) = true := by decide

-- (B) sinh(1.262) <= (3.6 - 1/3.6)/2 <= 1.8027 : 3.6^2 - 1 <= 2*1.8027*3.6
theorem sinhStep : (1296 - 100) * 1000 ≤ 2 * 18027 * 36 := by decide
-- (C) 1.8027 <= sqrt(13)/2 <= 1.80285 and 0.7*1.80285 <= 1.262
theorem yLow : 18027 ^ 2 ≤ 325 * 10 ^ 6 := by decide
theorem yHigh : 325 * 10 ^ 8 ≤ 180285 ^ 2 := by decide
theorem yScaled : 7 * 180285 ≤ 1262 * 1000 := by decide

-- (D) coth(0.027) <= 2/(0.054 - 0.054^2/2) <= 38.1, and 38.1^3 <= 55400
theorem cothStep : 2 * 10 ^ 7 ≤ 381 * (54000 * 2 - 54 * 54) / 2 := by decide
theorem cube : 381 ^ 3 ≤ 55400 * 1000 := by decide

-- (E) coefficients: (D-3)/4 >= 0.24 D for D >= 75; 0.24*0.7 = 0.168; 0.96^2+0.28^2 = 1;
--     0.168*0.96 >= 0.161; 0.168*0.56 >= 0.094; 0.094^2 >= 3*0.054^2
theorem collarLen : ∀ D : Nat, 75 ≤ D → 24 * D ≤ 25 * (D - 3) := by
  intro D h; omega
theorem c1 : 24 * 7 = 168 := by decide
theorem c2 : 96 ^ 2 + 28 ^ 2 = 100 ^ 2 := by decide
theorem c3 : 161 * 100 ≤ 168 * 96 := by decide
theorem c4 : 94 * 100 ≤ 168 * 56 := by decide
theorem c5 : 3 * 54 ^ 2 ≤ 94 ^ 2 := by decide

-- (F) e >= sum_{n<=7} 1/n! >= 2.718
theorem eLow : 2718 * 5040 ≤ (5040 + 5040 + 2520 + 840 + 210 + 42 + 7 + 1) * 1000 := by decide
-- (G) e^20 >= 2.718^20 >= 20001 (1/sinh and coth factors)
theorem e20 : 20001 * 1000 ^ 20 ≤ 2718 ^ 20 := by decide
-- (H) envelope constant: 4 * 2.0001 * 1.0001 * 55400 <= 443300
theorem envConst : 4 * 20001 * 10001 * 554 * 100 ≤ 443300 * 10 ^ 8 := by decide
-- (I) U constant: 7.5 * 443300^2 <= 1.474e12
theorem uConst : 75 * 443300 ^ 2 ≤ 1474 * 10 ^ 10 := by decide
-- (J) mr >= 110: e^{0.322 mr} >= e^35 >= 2.718^35 >= 1.474e14, so U < 1/100
theorem uFinal : 1474 * 10 ^ 11 * 1000 ^ 35 ≤ 2718 ^ 35 := by decide
-- (K) mr = 768: 0.161*768 >= 123 and 443300 * 32 <= 2.718^123, so each envelope < 1/32
theorem pass768a : 123 * 1000 ≤ 161 * 768 := by decide
theorem pass768b : 443300 * 32 * 1000 ^ 123 ≤ 2718 ^ 123 := by decide

end Collar2326

#print axioms Collar2326.expNeg
#print axioms Collar2326.divExact
#print axioms Collar2326.sinhStep
#print axioms Collar2326.yLow
#print axioms Collar2326.yHigh
#print axioms Collar2326.yScaled
#print axioms Collar2326.cothStep
#print axioms Collar2326.cube
#print axioms Collar2326.collarLen
#print axioms Collar2326.c1
#print axioms Collar2326.c2
#print axioms Collar2326.c3
#print axioms Collar2326.c4
#print axioms Collar2326.c5
#print axioms Collar2326.eLow
#print axioms Collar2326.e20
#print axioms Collar2326.envConst
#print axioms Collar2326.uConst
#print axioms Collar2326.uFinal
#print axioms Collar2326.pass768a
#print axioms Collar2326.pass768b
