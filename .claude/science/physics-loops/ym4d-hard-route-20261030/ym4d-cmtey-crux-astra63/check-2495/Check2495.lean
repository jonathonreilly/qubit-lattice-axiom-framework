/-
  Check 2495 (checker's own rebuild of the finite constants of the row 2485 return).
  Independent encoding: the continued fractions are computed by the FORWARD Wallis
  recurrence on integer partial numerators/denominators, not by the return's backward
  nesting.  For x = a/b:
    I_2/I_1(x) = a/(4b + a^2/(6b + a^2/(8b + ...)))      (partial denominators 2(n+1) b)
    I_1/I_0(x) = a/(2b + a^2/(4b + a^2/(6b + ...)))      (partial denominators 2n b)
  The n-th convergent (tail set to zero after n denominators) is A n / B n.
  Plain `decide` only; `#print axioms` after every theorem.
-/
namespace Check2495

/-- Forward Wallis recurrence for a/(c1 + a2/(c2 + a2/(c3 + ...))) with
    c_k = step * (k + shift) * b, first partial numerator a, later ones a^2.
    Returns (A_n, B_n, A_{n-1}, B_{n-1}). -/
def wallis (a b shift : Nat) : Nat → Nat × Nat × Nat × Nat
  | 0 => (0, 1, 1, 0)
  | n+1 =>
    let p := wallis a b shift n
    let c := 2 * (n + 1 + shift) * b
    let num := if n = 0 then a else a * a
    (c * p.1 + num * p.2.2.1, c * p.2.1 + num * p.2.2.2, p.1, p.2.1)

/-- convergent of I_2/I_1 at x = a/b after n denominators: (A, B) -/
def r2 (a b n : Nat) : Nat × Nat := let w := wallis a b 1 n; (w.1, w.2.1)
/-- convergent of I_1/I_0 at x = a/b after n denominators: (A, B) -/
def r1 (a b n : Nat) : Nat × Nat := let w := wallis a b 0 n; (w.1, w.2.1)

-- sanity: one denominator gives x/4 and x/2
theorem sanity1 : r2 19 20 1 = (19, 80) ∧ r1 19 20 1 = (19, 40) := by decide
#print axioms sanity1

-- two denominators at x = 1 give 6/25 for I_2/I_1 (the return's lower test value)
theorem sanity2 : (r2 1 1 2).1 * 25 = (r2 1 1 2).2 * 6 := by decide
#print axioms sanity2

-- (14) r(19/20) < 2292/10000 from the 5-denominator (odd, upper) convergent
theorem r19_upper : (r2 19 20 5).1 * 10000 < (r2 19 20 5).2 * 2292 := by decide
#print axioms r19_upper

-- (14) r(114/20) < 753/1000 from the 11-denominator (odd, upper) convergent,
-- and this convergent is >= 3/4 (so max(3/4, r(6 beta)) <= the convergent)
theorem r57_upper : (r2 114 20 11).1 * 1000 < (r2 114 20 11).2 * 753 ∧
    (r2 114 20 11).1 * 4 ≥ (r2 114 20 11).2 * 3 := by decide
#print axioms r57_upper

-- (14) direct rate test with the exact convergents (no decimal rounding):
-- q_*^2 = 25 r(19/20)^2 a_*^2 < (199/200)^2 with r <= A5/B5, a_*^2 <= A11/B11
theorem rate_direct :
    25 * (r2 19 20 5).1 ^ 2 * (r2 114 20 11).1 * 200 ^ 2 <
      (r2 19 20 5).2 ^ 2 * (r2 114 20 11).2 * 199 ^ 2 := by decide
#print axioms rate_direct

-- (14) the tree test: 5 r(411/500) < 1 from the 3-denominator (odd, upper) convergent
theorem tree_upper : 5 * (r2 411 500 3).1 < (r2 411 500 3).2 := by decide
#print axioms tree_upper

-- (14) the failure at beta = 1: 5 r(1) sqrt(3/4) > 1 from the 2-denominator (even, lower)
-- convergent, i.e. 3 * 25 * A^2 > 4 * B^2
theorem fails_one : 3 * 25 * (r2 1 1 2).1 ^ 2 > 4 * (r2 1 1 2).2 ^ 2 := by decide
#print axioms fails_one

-- section 12 comparisons at 19/20 with 2-denominator (lower) convergents:
-- 5D: 7 r sqrt(3/4) > 1;  U(1): 5 (I_1/I_0) sqrt(3/4) > 1
theorem five_d : 3 * 49 * (r2 19 20 2).1 ^ 2 > 4 * (r2 19 20 2).2 ^ 2 := by decide
#print axioms five_d
theorem circle : 3 * 25 * (r1 19 20 2).1 ^ 2 > 4 * (r1 19 20 2).2 ^ 2 := by decide
#print axioms circle

-- (7) the visit constant.  Polynomial identities checked at enough integer points:
-- 16*(1 - (3/4)(1-t) + (3/16)(1-t)^2) = 7 + 6t + 3t^2   (degree 2: three points)
theorem poly_expand :
    (∀ t : Fin 3, (16 : Int) - 12 * (1 - ((t.val : Nat) : Int)) + 3 * (1 - ((t.val : Nat) : Int)) ^ 2
        = 7 + 6 * ((t.val : Nat) : Int) + 3 * ((t.val : Nat) : Int) ^ 2) := by decide
#print axioms poly_expand
-- 576*(1 - g) with g = (1-e)(1+e/24)^2:  576 - (1-e)(24+e)^2 = 528 e + 47 e^2 + e^3
-- (degree 3: four points)
theorem g_expand :
    (∀ e : Fin 4, (576 : Int) - (1 - ((e.val : Nat) : Int)) * (24 + ((e.val : Nat) : Int)) ^ 2
        = 528 * ((e.val : Nat) : Int) + 47 * ((e.val : Nat) : Int) ^ 2 + ((e.val : Nat) : Int) ^ 3) := by decide
#print axioms g_expand
-- int_0^1 t^2 (7 + 6t + 3t^2)/16 dt = (7/3 + 6/4 + 3/5)/16 = 133/480;
-- then (527/576)(133/480) >= 1/4, so E g(T) <= 1 - (527/576)(133/480) <= 3/4
-- (also with the sharper 528/576 = 11/12 from g_expand)
theorem visit_const :
    (7 * 20 + 6 * 15 + 3 * 12) * 480 = 133 * 60 * 16 ∧
    527 * 133 * 4 ≥ 576 * 480 ∧ 528 * 133 * 4 ≥ 576 * 480 := by decide
#print axioms visit_const

-- (32): (2^16 - 1)/200 >= 64, and 240 * d^2 * 2^-64 <= 1/8 at d = 2^16;
-- Q <= 1/8 gives p_* <= (1/(1-Q) - 1)/2 = Q/(2(1-Q)) <= 1/14; 3/14 < 1/4
theorem thirtytwo :
    (2 ^ 16 - 1 : Nat) ≥ 200 * 64 ∧ 240 * 8 * (2 ^ 16 : Nat) ^ 2 ≤ 2 ^ 64 ∧
    1 * 14 ≤ 2 * (8 - 1) ∧ 3 * 4 < 14 := by decide
#print axioms thirtytwo

-- section 12 consumer: a <= 1/2, zbar >= 3/4 give c = (1+a)(1/zbar - 1) <= (3/2)(1/3) = 1/2,
-- and a^16 + c^16 <= 2/2^16 <= 1/200
theorem consumer : 2 * 200 ≤ (2 ^ 16 : Nat) := by decide
#print axioms consumer

-- (20)/(23): 6 log 2 > 3, i.e. 2^6 > e^3; with e < 272/100: 64 * 100^3 > 272^3
theorem six_log_two : 64 * 100 ^ 3 > (272 : Nat) ^ 3 := by decide
#print axioms six_log_two

-- section 12 moments.  Binary tetrahedral group 2T (24 elements): real coordinate times 2
-- is +-2 on {+-1} (2 elements), 0 on {+-i,+-j,+-k} (6), +-1 on the 16 half-integer units.
def twoT_x0 : List Int :=
  [2, -2] ++ List.replicate 6 0 ++ List.replicate 8 1 ++ List.replicate 8 (-1)
def q8_x0 : List Int := [1, -1] ++ List.replicate 6 0
-- E[x0^4] (2T) = sum (x0*2)^4 / (24 * 16) = 1/8;  E[x0^6] (2T) = sum (x0*2)^6/(24*64) = 3/32
-- E[x0^4] (Q8) = 1/4; SU(2) Haar: E x0^4 = 3/(4*6) = 1/8, E x0^6 = 15/(8*24) = 5/64
theorem moments :
    twoT_x0.length = 24 ∧ q8_x0.length = 8 ∧
    (twoT_x0.map (fun x => x ^ 4)).sum * 8 = 24 * 16 ∧
    (twoT_x0.map (fun x => x ^ 6)).sum * 32 = 3 * 24 * 64 ∧
    (q8_x0.map (fun x => x ^ 4)).sum * 4 = 8 ∧
    3 * 8 = 4 * 6 ∧ 15 * 64 = 5 * (8 * 24) ∧ 3 * 64 > 5 * 32 := by decide
#print axioms moments

end Check2495
