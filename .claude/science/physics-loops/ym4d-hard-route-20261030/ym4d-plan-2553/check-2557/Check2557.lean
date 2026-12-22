/-
Row 2557, check Ac of run A (row 2555) of PLAN 2553.1.
Integer facts quoted in check.md.  Arithmetic only: nothing here is a
statement about the Wilson law.  Plain `decide` and `omega`; no native_decide,
no sorry.
-/
namespace Check2557

/-- Default colouring degree of PLAN:75, d = (2*64+3)^4. -/
theorem degree_value : (2 * 64 + 3) ^ 4 = 294499921 := by decide
#print axioms degree_value

/-- PLAN:77: b/ell exceeds 3*(64+3)*(d+2). -/
theorem spacing_value : 3 * (64 + 3) * (294499921 + 2) = 59194484523 := by decide
#print axioms spacing_value

/-- A:110-113 with that spacing: L = 8*(ceil(4b/ell)+3) is at least this,
and the band price 12 L of (33) is at least the second number. -/
theorem layer_count :
    8 * ((4 * 59194484523 + 1) + 3) = 1894223504768 ∧
    12 * 1894223504768 = 22730682057216 := by decide
#print axioms layer_count

/-- A:173: the number of unordered pairs of the 2^4 children is 120 <= C_1 = (2^4)^2. -/
theorem pairs_le_C1 : 16 * 15 / 2 = 120 ∧ 120 ≤ (2 ^ 4) ^ 2 ∧ (2 ^ 4) ^ 2 = 256 := by decide
#print axioms pairs_le_C1

/-- A:221-224: D_1 = 4*(2+3) = 20 and C_2 = D_1*(72*8^4*C_1 + 8*16^4). -/
theorem C2_value :
    4 * (2 + 3) = 20 ∧ 20 * (72 * 8 ^ 4 * 256 + 8 * 16 ^ 4) = 1520435200 := by decide
#print axioms C2_value

/-- A:216-219: 2^(4(k+1)) < 16 * 8^4 * b_s turns 8 * 2^(4(k+1)) / b_s into 8 * 16^4. -/
theorem mixed_factor : 8 * (16 * 8 ^ 4) = 8 * 16 ^ 4 := by decide
#print axioms mixed_factor

/-- A:221: a side shrinks by at least 3/4 per round, so after three rounds a
length has left its dyadic interval (X, 2X]: 2 * (3/4)^3 < 1.  Hence at most
three rounds, twelve levels, share one k; D_1 = 20 is enough. -/
theorem rounds_per_k : 2 * 3 ^ 3 < 4 ^ 3 ∧ 3 * 4 ≤ 20 := by decide
#print axioms rounds_per_k

/-- The same fact with the lengths themselves: if n1 <= 2X and each next
length is at most 3/4 of the previous one, the fourth length is at most X. -/
theorem fourth_round_leaves (X n1 n2 n3 n4 : Nat) (h1 : n1 ≤ 2 * X)
    (h2 : 4 * n2 ≤ 3 * n1) (h3 : 4 * n3 ≤ 3 * n2) (h4 : 4 * n4 ≤ 3 * n3) :
    n4 ≤ X := by omega
#print axioms fourth_round_leaves

/-- (30),(33): prices 3 p_0 and 6 p_0 with p_0 = 2^4 corners. -/
theorem corner_prices : 3 * 2 ^ 4 = 48 ∧ 6 * 2 ^ 4 = 96 := by decide
#print axioms corner_prices

/-- A:185: u = 2^k is the least power of two that is >= 2n, so u < 4n;
v = 2^K is at least 8R; a local level has n < 2R.  Then u < v, and since
both are powers of two, k < K, i.e. k+1 <= K. -/
theorem top_fits (n R u v : Nat) (hu : u < 4 * n) (hn : n < 2 * R) (hv : 8 * R ≤ v) :
    u < v := by omega
#print axioms top_fits

/-- Whole-circle coupling of A:67: reserved mass 2/(3n) per child offset
does not exceed the child marginal 1/l as soon as l <= n. -/
theorem circle_column (n l : Nat) (h : l ≤ n) : 2 * l ≤ 3 * n := by omega
#print axioms circle_column

/-- Per-origin bookkeeping behind (28): with nonnegative losses eA, eB and
a score c, the three cases (both children touch, only A, only B) all give
c_+ <= 1_A eA + 1_B eB.  Stated over the integers after doubling. -/
theorem score_cases (c eA eB : Int) (hA : 0 ≤ eA) (hB : 0 ≤ eB) :
    (2 * c ≤ eA + eB → 2 * max c 0 ≤ 2 * (eA + eB)) ∧
    (c = eA → max c 0 ≤ eA) ∧ (c = eB → max c 0 ≤ eB) := by
  refine ⟨?_, ?_, ?_⟩ <;> intro h <;> omega
#print axioms score_cases

end Check2557
