/-
Row 2192 (gap-weak-construct-fable). Arithmetic used by Lemma L1 and by the kill test (F4).
Lean 4.36.0, Init only, `decide` on closed natural-number inequalities. No native_decide.
Each statement is the cleared-denominator form of the rational inequality named in its comment.
The kernel checks ONLY these integer inequalities. The analytic steps (Schwinger-Dyson identity,
cube identity, reflection positivity, Gaussian domination GD1 of row 1949) are hand arguments.
-/
namespace R2192

/-- (A1) second moment from GD1 at t = 1/2:  2 * ((1 - 1/2)^(-2) - 1) / (1/2)^2 = 24. -/
theorem A1_second_moment : 2 * (4 - 1) * 4 = 24 := by decide

/-- (A2) AM-GM constant at lambda = 5 with E x <= 2, E x^2 <= 24:
    2*lambda + 48/lambda = 98/5, i.e. 2*5*5 + 48 = 98. -/
theorem A2_third_moment : 2 * 5 * 5 + 48 = 98 := by decide

/-- (A3) per-plaquette remainder constant: 19 * (98/5) = 1862/5. -/
theorem A3_remainder : 19 * 98 = 1862 := by decide

/-- (A4) upper bound at Y1 = 2^20 (sqrt Y1 = 1024):  3 + (1862/5)/1024 <= 3364/1000. -/
theorem A4_upper : (3 * 1024 * 5 + 1862) * 1000 ≤ 3364 * (1024 * 5) := by decide

/-- (A5) lower bound at Y1 = 2^20:  1 - 2/2^20 - (1862/15)/1024 >= 8786/10000.
    Cleared with the common denominator 2^20 * 15 * 10000:
    8786 * 2^20 * 15 + 2 * 15 * 10000 + 1862 * 1024 * 10000 <= 10000 * 2^20 * 15. -/
theorem A5_lower :
    8786 * 2^20 * 15 + 2 * 15 * 10000 + 1862 * 1024 * 10000 ≤ 10000 * 2^20 * 15 := by decide

/-- (A6) mean plaquette upper bound:  (3364/1000 + 24/2^20)/2 <= 1683/1000. -/
theorem A6_mean_upper : 3364 * 2^20 + 24 * 1000 ≤ 2 * 1683 * 2^20 := by decide

/-- (A7) mean plaquette lower bound:  (8786/10000)/2 >= 4393/10000. -/
theorem A7_mean_lower : 2 * 4393 ≤ 8786 := by decide

/-- (A8) the lemma beats GD2 (y E q <= 2) from Y = 2^18 on (sqrt = 512):
    (3 + (1862/5)/512 + 24/2^18)/2 < 2. -/
theorem A8_beats_GD2 :
    3 * 512 * 5 * 2^18 + 1862 * 2^18 + 24 * 512 * 5 < 4 * 512 * 5 * 2^18 := by decide

/-- (F4-a) kill test, proved remainder at y = 100 (sqrt y = 10): the remainder term (1862/5)/10
    exceeds the whole leading term 3, so the proved upper bound is worse than GD2's 4 for y*a. -/
theorem F4a_remainder_at_100 : 3 * 5 * 10 + 1862 > 4 * 5 * 10 := by decide

/-- (F4-b) kill test, even with zero remainder and w = 1: the level-one interval [1, 3] for y*a has
    relative width (3 - 1)/(3/2) = 4/3 > 1/100. -/
theorem F4b_width : 4 * 100 > 3 * 1 := by decide

/-- (F4-c) the additive step needs relative precision 0.2575/y; at y = 100 that is below the
    criterion 1/100:  (2575/10000)/100 < 1/100, cleared: 2575 * 100 < 10000 * 100. -/
theorem F4c_needed : 2575 * 100 < 10000 * 100 := by decide

end R2192

#print axioms R2192.A1_second_moment
#print axioms R2192.A2_third_moment
#print axioms R2192.A3_remainder
#print axioms R2192.A4_upper
#print axioms R2192.A5_lower
#print axioms R2192.A6_mean_upper
#print axioms R2192.A7_mean_lower
#print axioms R2192.A8_beats_GD2
#print axioms R2192.F4a_remainder_at_100
#print axioms R2192.F4b_width
#print axioms R2192.F4c_needed
