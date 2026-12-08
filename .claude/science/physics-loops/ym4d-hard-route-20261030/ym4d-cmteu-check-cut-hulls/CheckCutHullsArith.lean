-- Row 2351 (check of row 2349). Integer facts used by the checker's own derivations.
-- Core Lean 4.36.0 only: omega and decide, no sorry, no native_decide.
-- Run: ~/.elan/bin/lean -j1 -M 4000 CheckCutHullsArith.lean

namespace CheckCutHulls

-- (Q) far regime. If d(P_i,P_j) > 8(Q+2r+4) and t >= d(P_i,P_j)/2, the comparison
-- radius m = t/2 keeps the Q-box of a changed hot mark outside the box and meets forget's r/64.
theorem far_regime (Q r t : Nat) (h : 8 * (Q + 2 * r + 4) < 2 * t) :
    t / 2 + Q < t ∧ r ≤ 64 * (t / 2) := by omega
#print axioms far_regime

-- Base balls of distinct marks are always in the far regime, and b >= 32 r for (K).
theorem base_pairs_far (Q r R b : Nat) (hR : Q + 2 * r + 4 ≤ R) (hb : 16 * R < b) :
    8 * (Q + 2 * r + 4) < b - 2 * R ∧ 32 * r ≤ b ∧ r < b - 2 * R := by omega
#print axioms base_pairs_far

-- (J), (M) near sum: z within r/4 of X, other hulls more than r from X.
-- Then the radius floor(r/2) box at z misses the other hulls and meets forget_cold's r/64.
theorem near_set_radius (r dX dY : Nat) (hr : 65536 ≤ r) (hX : 4 * dX < r)
    (hsep : r + 1 ≤ dX + dY) : r / 2 < dY ∧ r ≤ 64 * (r / 2) := by omega
#print axioms near_set_radius

-- (K), (N): the near set of X lies in q boxes of side at most 9r+1.
theorem near_box_side (r : Nat) : 2 * (4 * r + r / 4) + 1 ≤ 9 * r + 1 := by omega
#print axioms near_box_side

-- (H) and (Q): fixed points of the random-scan recurrences, multiplied by 2N.
-- M' = (1 - 1/(2N)) M + B/N has fixed point M = 2B; M' = (1 - 1/(2N)) M + 2/N has fixed point M = 4.
-- Both are (2N-1) M + M = 2N M, the source term being M/(2N) times 2N.
theorem recurrence_fixed_points (N M : Nat) (hN : 1 ≤ N) :
    (2 * N - 1) * M + M = 2 * N * M := by
  have h : 2 * N - 1 + 1 = 2 * N := by omega
  rw [← Nat.succ_mul, Nat.succ_eq_add_one, h]
#print axioms recurrence_fixed_points

-- Depth-zero switch: cut costs 6(1-c(v)) (hot u, hole), 6(1-c(v)) + 6(1-c(u)) (u just below),
-- 0 and 6(1-c(u)) with v switched to one. The four-value difference vanishes (any ring).
theorem depth_zero_switch (cv cu : Int) :
    (6 * cv) - (6 * cv + 6 * cu) - 0 + (6 * cu) = 0 := by omega
#print axioms depth_zero_switch

-- (O) conversion: from 4 exp(-120 nu m0) <= exp(-nu m0), log 4 >= 1 and 32 m0 <= r:
-- 1/nu <= 119 m0 / log 4 <= 119 r / 32 < 4 r.
theorem chain_tail_rate (r : Nat) (hr : 1 ≤ r) : 119 * r < 4 * 32 * r := by omega
#print axioms chain_tail_rate

end CheckCutHulls
