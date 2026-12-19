/-! Row 2265. Independent cleared-denominator encodings of the margins that the
    row-2247 proofs use, plus the margins of the conditional doubling answer.
    Core Lean only; plain decide. -/
namespace R2265

-- (8)/(9) margin, encoded differently from R2247.propagated_budget:
-- 1/128 + 1/3844 < 1/64  <->  3844 + 128 < 2*3844 (multiply by 128*3844).
theorem join_margin : 3844 + 128 < 2 * 3844 ∧ 4 * (31 * 31) = 3844 := by decide
#print axioms join_margin

-- (9): ((1/31)^2)/8 = 1/7688.
theorem trace_denominator : 31 * 31 * 8 = 7688 := by decide
#print axioms trace_denominator

-- (10) in product form: (1 + 1/7688)(1 + 1/6000) < 1 + 3/10000.
theorem charged_product : 7689 * 6001 * 10000 < 10003 * 7688 * 6000 := by decide
#print axioms charged_product

-- (11) margin checked directly for N = 64..95: 9 N^3 2^(1 - N/2) <= 1/64,
-- i.e. 64 * 9 * N^3 * 2 <= 2^(N/2) (floor division).
theorem strong_window :
    (List.range 32).all (fun i => 64 * 9 * (64 + i)^3 * 2 ≤ 2^((64 + i) / 2)) = true := by decide
#print axioms strong_window

-- Doubling answer, C = 1 instance: x = 8*C*eps = 1/8, e^x - 1 <= x/(1-x) = 1/7,
-- (1/7)^2/4 = 1/196 <= eps = 1/64.
theorem doubling_instance : 64 ≤ 196 ∧ 8 * 7 = 56 := by decide
#print axioms doubling_instance

-- Doubling answer, general threshold algebra at C = 3: eps = 1/(64*9) = 1/576,
-- x = 8*3/576 = 1/24 <= 1/2, (2x)^2/4 = x^2 = 1/576 <= eps.
theorem doubling_C3 : 24 * 24 = 576 ∧ 8 * 3 * 24 = 576 := by decide
#print axioms doubling_C3

end R2265
