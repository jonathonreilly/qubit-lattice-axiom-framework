/-
  Check 2505 (independent check of plan-F-astra63.md, FINISH row 2504).
  Written by the checker from its own derivation; it does not reuse
  ym4d-plan-F-2504/F.lean. Core Lean only. Tactics: decide, omega, simp, grind.
  Conventions. A rational exponent identity a/b = c/d is checked as a*d = b*c.
  Exponents of beta are in units of 1/2048, so r = beta^(1/64) = beta^(32/2048),
  r^alpha = beta^(1/2048) (alpha = 1/32), beta^delta = beta^(8/2048) (delta = 1/256),
  R = beta^(1/8) = beta^(256/2048), sqrt beta = beta^(1024/2048).
-/

namespace Check2505

/-- a/b = c/d, cleared. -/
def qeq (a b c d : Int) : Prop := a * d = b * c

instance (a b c d : Int) : Decidable (qeq a b c d) := by
  unfold qeq; infer_instance

/-! ## A. Transfer lemma (3)-(4) and the choice of u in (36), (47) -/

/-- (4): p = 8/3. ||psi||_p^p <= ||psi||_inf^(p-2) ||psi||_2^2 gives the exponent
(p-2)/p = 1/4 of 1/c; two tensor factors cost 1/2, so c * c^(-1/2) = c^(1/2);
(sqrt f)^(8/3) = f^(4/3); f = f^(4/3) f^(-1/3) (clipping at R);
square root of the clipped mass: (8/3)/2 = 4/3 and (1/3)/2 = 1/6. -/
theorem holderExponents :
    qeq (8 - 2*3) 8 1 4 ∧            -- (p-2)/p = 1/4 with p = 8/3
    qeq (4 - 2*1) 4 1 2 ∧            -- 1 - 2*(1/4) = 1/2
    qeq (1*8) (2*3) 4 3 ∧            -- (1/2)*(8/3) = 4/3
    qeq (4 - 1) 3 1 1 ∧              -- 4/3 - 1/3 = 1
    qeq 8 (3*2) 4 3 ∧                -- (8/3)/2 = 4/3
    qeq 1 (3*2) 1 6 := by            -- (1/3)/2 = 1/6
  decide

/-- (3): R = u^(-3). R^(-1/6) = u^(1/2); u^(-3/2) * R = u^(-9/2). -/
theorem clipExponents :
    qeq (3*1) 6 1 2 ∧                -- (-3)*(-1/6) = 1/2
    qeq (-3 - 2*3) 2 (-9) 2 := by    -- -3/2 + (-3) = -9/2
  decide

/-- (36): u = beta^(-eta/10), b_P = O(beta^(-eta/2)). In units of eta/20:
sqrt u gives -1; u^(-9/2) b_P gives 9 - 10 = -1.
(47) with b = O(beta^(-eta)), u = beta^(-eta/5): in units of eta/10, -1 and 9 - 10. -/
theorem uChoice :
    (-2 : Int) / 2 = -1 ∧ 9 * 2 / 2 - 10 = (-1 : Int) ∧
    (-2 : Int) / 2 = -1 ∧ 9 * 2 / 2 - 10 = (-1 : Int) := by
  decide

/-! ## B. Algebra used in the proofs -/

/-- (6)-(3) preparatory: the one-radius inequality of (13) rearranged.
From F' <= c (F - F') + b with the shift by b. -/
theorem shellRearrange (Fp F c b : Int)
    (h : Fp ≤ c * (F - Fp) + b) : (1 + c) * (Fp - b) ≤ c * (F - b) := by
  have e1 : (1 + c) * (Fp - b) = Fp - b + c * Fp - c * b := by
    simp only [Int.add_mul, Int.one_mul, Int.mul_sub]; omega
  have e2 : c * (F - Fp) = c * F - c * Fp := Int.mul_sub c F Fp
  have e3 : c * (F - b) = c * F - c * b := Int.mul_sub c F b
  rw [e1, e3]; rw [e2] at h; omega

/-- (17): Gaussian completion, scalar form multiplied by 2 beta:
(beta s + theta)^2 - 2 beta theta s = beta^2 s^2 + theta^2. -/
theorem gaussianCompletion (be s th : Int) :
    (be * s + th)^2 - 2 * be * th * s = be^2 * s^2 + th^2 := by
  grind

/-- (20): Chernoff optimisation at lambda = s/2 (s = r^alpha), times 8:
8*(lambda^2/2 - lambda*s/2) with 2*lambda = s equals -s^2. -/
theorem chernoffOpt (s : Int) : s^2 - 2 * s * s = -(s^2) := by
  grind

/-- (20): a vector in R^4 has some coordinate of size at least half its norm:
if all four squares are at most m then the sum is at most 4m. -/
theorem fourCoordinates (a b c d m : Nat)
    (ha : a ≤ m) (hb : b ≤ m) (hc : c ≤ m) (hd : d ≤ m) : a + b + c + d ≤ 4 * m := by
  omega

/-- (31) Schur step: 2xy <= x^2 + y^2 over Int (via (x-y)^2 >= 0). -/
theorem schurStep (x y : Int) : 2 * x * y ≤ x^2 + y^2 := by
  have h : 0 ≤ (x - y)^2 := Int.sq_nonneg (x - y)
  have e : (x - y)^2 = x^2 + y^2 - 2 * x * y := by grind
  omega

/-- (31): variance of a sum of three, and (35)/(38): of a difference of two. -/
theorem threeSum (a b c : Int) : (a + b + c)^2 ≤ 3 * (a^2 + b^2 + c^2) := by
  have h1 : 0 ≤ (a - b)^2 := Int.sq_nonneg _
  have h2 : 0 ≤ (b - c)^2 := Int.sq_nonneg _
  have h3 : 0 ≤ (a - c)^2 := Int.sq_nonneg _
  have e : 3 * (a^2 + b^2 + c^2) - (a + b + c)^2
      = (a - b)^2 + (b - c)^2 + (a - c)^2 := by grind
  omega

theorem twoDiff (a b : Int) : (a - b)^2 ≤ 2 * a^2 + 2 * b^2 := by
  have h : 0 ≤ (a + b)^2 := Int.sq_nonneg _
  have e : 2 * a^2 + 2 * b^2 - (a - b)^2 = (a + b)^2 := by grind
  omega

/-- (38): with theta >= 8 l, theta/2 - 2 l >= theta/4 (times 4). -/
theorem retainedResponse (th l : Int) (h : 8 * l ≤ th) : th ≤ 2 * th - 8 * l := by
  omega

/-! ## C. Exponent ledger for sections 4-7 (beta units of 1/2048) -/

theorem ledger :
    -- r^16+alpha / sqrt beta, r^12 / sqrt beta, r^(20+2 alpha)/sqrt beta, and times r^alpha
    (32*16 + 1 : Int) < 1024 ∧ (32*12 : Int) < 1024 ∧ (32*20 + 2 : Int) < 1024 ∧
    (32*20 + 3 : Int) < 1024 ∧
    -- (25): r^(8+alpha) chord from O(r^8) swaps of chord r^alpha/sqrt beta
    (32*8 + 1 : Int) < 1024 ∧
    -- (27): T* = r^(7/4): r^(1/2+alpha) T*^(-1/2) = r^(-11/32), in units r^(1/32)
    (16 + 1 - 28 : Int) = -11 ∧ (56 : Int) ≤ 64 ∧ (64 - 56 : Int) > 0 ∧
    -- (27) replacement F -> dA^c paired with ||w||_1 <= r^2: r^(10+2 alpha)/sqrt beta
    (32*10 + 2 : Int) < 1024 ∧
    -- (29): r^alpha r^(-11/32) = r^(-10/32) <= r^(-1/4) = r^(-8/32)
    (1 - 11 : Int) ≤ -8 ∧
    -- (30): r^(8+3 alpha) beta^(-3/2) <= beta^(-1) r^(-1/4)
    (32*8 + 3 - 3072 : Int) ≤ -2048 - 8 ∧
    -- (33): beta^(2+delta) beta^(-2) r^(-1/2) -> beta^(-1/256)
    (8 - 16 : Int) = -8 ∧
    -- (33): beta^(-1) r^36 and (22): beta^(-1) r^4
    (-2048 + 36*32 : Int) < 0 ∧ (-2048 + 4*32 : Int) < 0 ∧
    -- (33): cutoff derivative r^16 squared times bad count r^4
    (2*16 + 4 : Int) = 36 ∧
    -- (33): u-trace beta^(2+delta-20)
    (2*2048 + 8 - 20*2048 : Int) < 0 ∧
    -- (13): R^4 = beta^(1/2); m = R^(1/2); 4r + C' log beta < m needs 1/64 < 1/16
    (4*256 : Int) = 1024 ∧ (256/2 : Int) = 128 ∧ (32 : Int) < 128 ∧
    -- (13): R^4 log beta / beta -> 0
    (4*256 - 2048 : Int) < 0 ∧
    -- (20): r^(2 alpha) = beta^(1/1024)
    (2*1 : Int) * 1024 = 2048 := by
  decide

/-- (13): with m = sqrt R and R = beta^(1/8), ((m+1)/(R+1))^(1/(1+C0)) is
beta^(-1/(16(1+C0))): the exponent (1/2)*(1/8) = 1/16. -/
theorem shellExponent : qeq (1*1) (2*8) 1 16 := by decide

/-- (31): eta = (1/2) min(eps, 1/256) with the (33) gain beta^(-1/256) = beta^(-8/2048). -/
theorem windowGain : (8 : Int) * 256 = 2048 := by decide

/-! ## D. Section 3 (extension) scaling -/

theorem extensionScaling :
    -- (8): l * N^(1/4) * N^(-1/2) with N = l^3 gives l^(1/4) (quarters: 4 + 3 - 6 = 1)
    (4 + 3 - 6 : Int) = 1 ∧
    -- (9): Morrey r * r^(-3/4) = r^(1/4)
    (4 - 3 : Int) = 1 ∧
    -- (11): R^(3/4) * R^(-1) * R^(1/2) = R^(1/4)
    (3 - 4 + 2 : Int) = 1 ∧
    -- inside: sum |1-W|^4 <= R * (R^(1/4) sqrt E)^4 = R^2 E^2
    (1 + 1 : Int) = 2 ∧
    -- inside: sum |1-W|^2 <= R * (R^3)^(1/2) (R E^2)^(1/2) = R^3 E  (halves: 2 + 3 + 1 = 6)
    (2 + 3 + 1 : Int) = 2 * 3 ∧
    -- cutoff gradient: R^(-2) * R^3 E = R E
    (-2 + 3 : Int) = 1 := by
  decide

/-- (7): R^2 E^2 <= R E when R E <= 1 (in naturals with x = R E scaled by k). -/
theorem quarticAbsorb (x k : Nat) (h : x ≤ k) : x * x ≤ k * x := Nat.mul_le_mul_right x h

/-! ## E. Physical budget (40)-(43) -/

/-- e^(D_B) <= M(B)^2 and M(B/2)^(1/2) give exponent (5/2) C_Q; K_L^(-1/4) gives
-3 (C_Q + 1); the total is at most -3 (doubled: 5C - 6(C+1) <= -6). -/
theorem physicalBudget (c : Int) (hc : 0 ≤ c) : 5 * c - 6 * (c + 1) ≤ -6 := by omega

/-- 2 + 1/2 = 5/2, and (K^(-1/2))^(1/2) = K^(-1/4): (1/2)*(1/2) = 1/4. -/
theorem physicalBudget2 : qeq (2*2 + 1) 2 5 2 ∧ qeq (1*1) (2*2) 1 4 := by decide

/-- (40): ||f - g||_1 <= 2 (sum_{i>K} c_i^2)^(1/2), with sum_{i>K} c_i^2 <= S^2/K
because (K+1) c_{K+1} <= S for a decreasing nonnegative sequence: the finite core: if (K+1) c <= S (c = c_{K+1}), T <= S (T = tail sum) and
Q <= c T (Q = tail of squares), then (K+1) Q <= S^2. -/
theorem tailCore (S K c T Q : Nat)
    (h1 : (K + 1) * c ≤ S) (h2 : T ≤ S) (h3 : Q ≤ c * T) : (K + 1) * Q ≤ S * S := by
  have a1 : (K + 1) * Q ≤ (K + 1) * (c * T) := Nat.mul_le_mul_left _ h3
  have a2 : (K + 1) * (c * T) = ((K + 1) * c) * T := (Nat.mul_assoc _ _ _).symm
  have a3 : ((K + 1) * c) * T ≤ S * T := Nat.mul_le_mul_right _ h1
  have a4 : S * T ≤ S * S := Nat.mul_le_mul_left _ h2
  omega

/-! ## F. Comparators -/

/-- Section 9: Var W <= b^2/(k q^8) with b <= y, k ~ y^(2+delta): exponent 2 - (2+delta) = -delta;
4k links with delta = 1/256 matches the |S| <= C beta^(2+1/256) of (47). -/
theorem listExponents : (2*256 - (2*256 + 1) : Int) = -1 ∧ (2*256 + 1 : Int) = 513 := by decide

/-- Section 10: two-state transfer P_+ + e^(-1/d) P_-; half-period entries (a +- b)/(2a)
with r0 = b/a. Squares: sum and difference; correlation 2 r0/(1 + r0^2). -/
theorem signAlgebra (a b : Int) :
    (a + b)^2 + (a - b)^2 = 2 * (a^2 + b^2) ∧
    (a + b)^2 - (a - b)^2 = 4 * a * b ∧
    2 * (4 * a * b) = 4 * (2 * a * b) := by
  refine ⟨?_, ?_, ?_⟩ <;> grind

/-- Section 10: the per-cell doubled-period cost 2 log(1+x) - log(1+x^2) is positive
for x = e^(-t) > 0 because (1+x)^2 - (1+x^2) = 2x. -/
theorem cellCostPositive (x : Int) : (1 + x)^2 - (1 + x^2) = 2 * x := by grind

/-- Section 10: Cov(2 sigma - 1, sigma') = corr/2 since sigma' = ((2 sigma' - 1) + 1)/2
and Var(2 sigma - 1) = 1 for a fair bit: (1/2) * (2 r/(1+r^2)) = r/(1+r^2). -/
theorem halfCorrelation : qeq (1*2) (2*1) 1 1 := by decide

end Check2505

#print axioms Check2505.holderExponents
#print axioms Check2505.clipExponents
#print axioms Check2505.uChoice
#print axioms Check2505.shellRearrange
#print axioms Check2505.gaussianCompletion
#print axioms Check2505.chernoffOpt
#print axioms Check2505.fourCoordinates
#print axioms Check2505.schurStep
#print axioms Check2505.threeSum
#print axioms Check2505.twoDiff
#print axioms Check2505.retainedResponse
#print axioms Check2505.ledger
#print axioms Check2505.shellExponent
#print axioms Check2505.windowGain
#print axioms Check2505.extensionScaling
#print axioms Check2505.quarticAbsorb
#print axioms Check2505.physicalBudget
#print axioms Check2505.physicalBudget2
#print axioms Check2505.tailCore
#print axioms Check2505.listExponents
#print axioms Check2505.signAlgebra
#print axioms Check2505.cellCostPositive
#print axioms Check2505.halfCorrelation
