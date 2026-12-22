/- Check 2556 (argument U1 of row 2554): the small exact integer facts that the written proof in check.md uses.
   Core Lean only. No sorry, no native_decide. The analytic steps are hand proofs and are not in this file. -/
namespace Check2556

/-- step 3: two non-backtracking paths of length two from one vertex of a k-regular tree coincide with
    probability `1/(k(k-1))`, and `k(k-1) ≥ 6` for `k ≥ 3`. -/
theorem confluence_denominator {k : Nat} (h : 3 ≤ k) : 6 ≤ k * (k - 1) := by
  have h2 : 2 ≤ k - 1 := by omega
  calc 6 = 3 * 2 := rfl
    _ ≤ k * (k - 1) := Nat.mul_le_mul h h2

/-- step 3: `1 - 1/6 - 1/6 = 2/3` and `(2/3)^2 = 4/9`, cross-multiplied. -/
theorem event_arithmetic : (6 - 1 - 1) * 3 = 2 * 6 ∧ (2 * 2) * 9 = 4 * (3 * 3) := by decide

/-- step 3: the closed 1-neighbourhood of a path with `D+1` vertices in a k-regular graph has at most
    `(D+1) + k(D+1) = (k+1)(D+1)` vertices. -/
theorem neighbourhood_size (k D : Nat) : (D + 1) + k * (D + 1) = (k + 1) * (D + 1) := by
  rw [Nat.add_mul, Nat.one_mul, Nat.add_comm]

/-- step 3: with an integer time `T' ≤ x + 1`, `12kT'+1 ≤ 12k(x+1)+1 ≤ (12k+1)(x+1)`; this gives a constant
    `c` that does not depend on `j`. -/
theorem constant_independent_of_j (k x : Nat) : 12 * k * (x + 1) + 1 ≤ (12 * k + 1) * (x + 1) := by
  rw [Nat.add_mul, Nat.one_mul]; omega

/-- the law: `k > 2√(k-1)` for `k ≥ 3`, so `λ = k - 2√(k-1) > 0`. -/
theorem gap_positive {k : Nat} (h : 3 ≤ k) : 4 * (k - 1) < k * k := by
  by_cases h3 : k = 3
  · subst h3; decide
  · have h4 : 4 ≤ k := by omega
    have : 4 * k ≤ k * k := Nat.mul_le_mul_right k h4
    omega

/-- step 3: a closed walk of length at most `2R` is shorter than the girth as soon as `2R+1 ≤ g`. -/
theorem girth_condition {R g : Nat} (h : 2 * R + 1 ≤ g) : 2 * R < g := by omega

/-- (21) of PLAN, used in section 8: the windows `[2n,3n]` overlap for `n ≥ 2`. -/
theorem windows {n : Nat} (h : 2 ≤ n) : 2 * (n + 1) ≤ 3 * n := by omega

/-! The instance `p = 5`, `q = 13` of the cited family (guide G2) and the admissible degree `k = p + 1 = 6`. -/

def isPrime (n : Nat) : Bool := decide (2 ≤ n) && (List.range n).all fun d => d < 2 || n % d != 0

theorem lps_parameters :
    isPrime 5 = true ∧ isPrime 13 = true ∧ 5 % 4 = 1 ∧ 13 % 4 = 1 ∧ (5 * 5 + 1) % 13 = 0 ∧
    13 * (13 * 13 - 1) = 2184 := by decide

/-- 5 is not a square modulo 13, so the Legendre symbol is -1 and the paper's graph is the bipartite one on PGL(2,13). -/
theorem five_nonresidue_mod_13 : ((List.range 13).all fun x => (x * x) % 13 != 5) = true := by decide

/-- 5 is a square modulo 29 (11² = 121 = 4·29 + 5): the first prime `q ≡ 1 (mod 4)` giving the non-bipartite case. -/
theorem five_residue_mod_29 : (11 * 11) % 29 = 5 ∧ isPrime 29 = true ∧ 29 % 4 = 1 := by decide

/-- the number of `(a0,a1,a2,a3)` with `a0` odd and positive, `a1,a2,a3` even, and sum of squares 5 is `p + 1 = 6`.
    Entries are coded as `a0 ∈ {1,3}` and `ai = 2(ci - 1)`, `ci ∈ {0,1,2}`. -/
def gens : List (Nat × Nat × Nat × Nat) :=
  ([1, 3].flatMap fun a0 => (List.range 3).flatMap fun c1 => (List.range 3).flatMap fun c2 =>
    (List.range 3).map fun c3 => (a0, c1, c2, c3)).filter fun (a0, c1, c2, c3) =>
      let sq := fun (c : Nat) => if c = 1 then 0 else 4
      a0 * a0 + sq c1 + sq c2 + sq c3 == 5

theorem generator_count : gens.length = 6 := by decide

/-- (7) of PLAN, the polynomial fact behind `(3 - √(1+8r))/2 ≥ (1-r)^2` with `t = 1 - r`:
    `(3 - 2t²)² - (9 - 8t) = 4t(t-1)²(t+2)`, checked here as an identity of integer polynomials on a grid
    that determines a polynomial of degree 4 (five points suffice; 41 are checked). -/
theorem margin_polynomial_grid :
    ((List.range 41).all fun i =>
      let t : Int := (i : Int) - 20
      (3 - 2 * t * t) * (3 - 2 * t * t) - (9 - 8 * t) == 4 * t * (t - 1) * (t - 1) * (t + 2)) = true := by decide

end Check2556

#print axioms Check2556.confluence_denominator
#print axioms Check2556.event_arithmetic
#print axioms Check2556.neighbourhood_size
#print axioms Check2556.constant_independent_of_j
#print axioms Check2556.gap_positive
#print axioms Check2556.girth_condition
#print axioms Check2556.windows
#print axioms Check2556.lps_parameters
#print axioms Check2556.five_nonresidue_mod_13
#print axioms Check2556.five_residue_mod_29
#print axioms Check2556.generator_count
#print axioms Check2556.margin_polynomial_grid
