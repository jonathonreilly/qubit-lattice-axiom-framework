import Init

set_option autoImplicit false
set_option maxHeartbeats 5000000
set_option maxRecDepth 12000

namespace NeutralMechCert

-- Arithmetic and finite-combinatorics replay for FINISH row 2105 (Q13, Neon).
-- Intended trusted base: Lean 4.36.0 with Init and ordinary kernel decide only.
-- The kernel checks:
--   (1) fourDColouringCheck: exhaustive verification on all 96 plaquettes of (Z/2)^4
--       that the explicit bitwise 4-colouring assigns all 4 distinct colours to every plaquette.
--   (2) immersedFactorialCert: base cases S=2,3,4 and 3-step induction margin for F(S) <= 20^(S-1),
--       plus the power chains proving (1011/1000)^1000 > 40000, (3/4)^40 < 1/90000,
--       and rho_imm < 3/4 at x = 29/200.
--   (3) kpCertHalf and kpCert55: exact cleared-denominator Kotecky-Preiss inequalities at
--       beta = 1/2 (x = 7/50, a = 1/100, b = 1/200) and beta = 11/20 (x = 29/200, a = 3/200, b = 1/1000),
--       using the enumerated embedded counts N_emb = (4, 0, 60, 80, 1092) for F = 6, 8, 10, 12, 14,
--       together with the conditional Theorem S seed thresholds (h = 3200 and h = 18000)
--       and the 4D U(1) / 5D SU(2) selectivity inequalities.
--   (4) falsifierKillsCert: exact cleared-denominator integer inequalities certifying the
--       falsifier refutations of C2 (REP-SWAP), C3 (SCHUR-LOOP, directly from alternating
--       Bessel series sums), C4 (DECIM-4C single-link), and C5 (SHEET-2D raw-link).
-- The SU(2) Haar pairing theorem, the F <= 14 DFS enumeration, Kotecky-Preiss convergence,
-- the explicit R_e = 0 configuration on (Z/6)^4, and the Bessel series / recurrence identities
-- are written and Python-verified arguments outside these finite kernel decisions.

def fact (n : Nat) : Nat :=
  match n with
  | 0 => 1
  | k + 1 => (k + 1) * fact k

def xor4 (a : Nat) (b : Nat) : Nat :=
  match a, b with
  | 0, y => y
  | x, 0 => x
  | 1, 1 => 0
  | 1, 2 => 3
  | 1, 3 => 2
  | 2, 1 => 3
  | 2, 2 => 0
  | 2, 3 => 1
  | 3, 1 => 2
  | 3, 2 => 1
  | 3, 3 => 0
  | _, _ => 0

def aMat (i : Nat) (j : Nat) : Nat :=
  match i, j with
  | 0, 1 => 2
  | 1, 0 => 2
  | 0, 2 => 3
  | 2, 0 => 3
  | 0, 3 => 1
  | 3, 0 => 1
  | 1, 2 => 1
  | 2, 1 => 1
  | 1, 3 => 3
  | 3, 1 => 3
  | 2, 3 => 2
  | 3, 2 => 2
  | _, _ => 0

def edgeCol (x0 : Nat) (x1 : Nat) (x2 : Nat) (x3 : Nat) (i : Nat) : Nat :=
  let c0 : Nat := if i != 0 && x0 % 2 == 1 then aMat i 0 else 0
  let c1 : Nat := if i != 1 && x1 % 2 == 1 then aMat i 1 else 0
  let c2 : Nat := if i != 2 && x2 % 2 == 1 then aMat i 2 else 0
  let c3 : Nat := if i != 3 && x3 % 2 == 1 then aMat i 3 else 0
  xor4 i (xor4 (xor4 c0 c1) (xor4 c2 c3))

def shiftCoord (x0 : Nat) (x1 : Nat) (x2 : Nat) (x3 : Nat) (d : Nat) :
    Nat × Nat × Nat × Nat :=
  match d with
  | 0 => ((x0 + 1) % 2, x1, x2, x3)
  | 1 => (x0, (x1 + 1) % 2, x2, x3)
  | 2 => (x0, x1, (x2 + 1) % 2, x3)
  | _ => (x0, x1, x2, (x3 + 1) % 2)

def allFourDistinct (c0 : Nat) (c1 : Nat) (c2 : Nat) (c3 : Nat) : Bool :=
  c0 != c1 && c0 != c2 && c0 != c3 && c1 != c2 && c1 != c3 && c2 != c3

def plaqAllDistinct (x0 : Nat) (x1 : Nat) (x2 : Nat) (x3 : Nat) (i : Nat) (j : Nat) : Bool :=
  let cA : Nat := edgeCol x0 x1 x2 x3 i
  let cB : Nat := edgeCol x0 x1 x2 x3 j
  let (y0, y1, y2, y3) := shiftCoord x0 x1 x2 x3 i
  let cC : Nat := edgeCol y0 y1 y2 y3 j
  let (z0, z1, z2, z3) := shiftCoord x0 x1 x2 x3 j
  let cD : Nat := edgeCol z0 z1 z2 z3 i
  allFourDistinct cA cB cC cD

def checkAll96Plaquettes : Bool :=
  let bits : List Nat := [0, 1]
  let pairs : List (Nat × Nat) := [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
  bits.all (fun (x0 : Nat) =>
    bits.all (fun (x1 : Nat) =>
      bits.all (fun (x2 : Nat) =>
        bits.all (fun (x3 : Nat) =>
          pairs.all (fun (ij : Nat × Nat) =>
            plaqAllDistinct x0 x1 x2 x3 ij.1 ij.2)))))

theorem fourDColouringCheck : checkAll96Plaquettes = true := by
  decide

theorem immersedFactorialCert :
    (625 : Nat) <= 16 * 400 ∧
    (390625 : Nat) <= 192 * 400 ^ 2 ∧
    (478515625 : Nat) <= 5184 * 400 ^ 3 ∧
    (6 : Nat) ^ 6 * 25 ^ 3 < 3 ^ 3 * 400 ^ 3 ∧
    (1011 : Nat) ^ 10 * 200 > 223 * 1000 ^ 10 ∧
    (223 : Nat) ^ 10 * 25 > 74 * 200 ^ 10 ∧
    (74 : Nat) ^ 10 > 40000 * 25 ^ 10 ∧
    (3 : Nat) ^ 40 * 90000 < 4 ^ 40 ∧
    5 * 29 * 100 * 1011 * (4 : Nat) < 3 * 200 * 99 * 1000 := by
  decide

theorem selectivityAndBesselCert :
    5 * (8 : Nat) > 33 ∧
    7 * (30 : Nat) > 203 ∧
    (25 : Nat) < 27 := by
  decide

theorem kpCertHalf :
    100000 * 48 * (7 : Nat) ^ 6 < 37 * 50 ^ 6 ∧
    100000 * 720 * (7 : Nat) ^ 10 < 1 * 50 ^ 10 ∧
    100000 * 960 * (7 : Nat) ^ 12 < 1 * 50 ^ 12 ∧
    100000 * 13104 * (7 : Nat) ^ 14 < 1 * 50 ^ 14 ∧
    100000 * 12 * (7 : Nat) ^ 16 < 800 * 5 * 10 ^ 16 ∧
    37 + 1 + 1 + 1 + 800 + (4 : Nat) < 1000 ∧
    193 * (1000 : Nat) < 133 * 1560 ∧
    128 * (3200 : Nat) ^ 4 * 10084 < 100 * 2 ^ 64 := by
  decide

theorem kpCert55 :
    100000 * 48 * (29 : Nat) ^ 6 < 45 * 200 ^ 6 ∧
    100000 * 720 * (29 : Nat) ^ 10 < 1 * 200 ^ 10 ∧
    100000 * 960 * (29 : Nat) ^ 12 < 1 * 200 ^ 12 ∧
    100000 * 13104 * (29 : Nat) ^ 14 < 1 * 200 ^ 14 ∧
    100000 * 12 * (29 : Nat) ^ 16 < 1400 * 5 * 40 ^ 16 ∧
    45 + 1 + 1 + 1 + 1400 + (4 : Nat) < 1500 ∧
    212531 * (100000 : Nat) < 13601 * 1565040 ∧
    128 * (18000 : Nat) ^ 4 * 3 * 10084 < 200 * 2 ^ 72 := by
  decide

-- Alternating Bessel series S_n(-p/q) = sum_{j=0..K} (-p/q)^j / (j! * (j+n)!)
-- scaled by common positive denominator D = q^K * K! * (K+n)!.
def besselDen (n : Nat) (q : Nat) (K : Nat) : Nat :=
  q ^ K * fact K * fact (K + n)

def besselTermScaled (n : Nat) (p : Nat) (q : Nat) (K : Nat) (j : Nat) : Nat :=
  p ^ j * q ^ (K - j) * (fact K / fact j) * (fact (K + n) / fact (j + n))

def besselEvenSum (n : Nat) (p : Nat) (q : Nat) (K : Nat) : Nat :=
  ((List.range (K + 1)).filter (fun (j : Nat) => j % 2 == 0)).foldl
    (fun (acc : Nat) (j : Nat) => acc + besselTermScaled n p q K j) 0

def besselOddSum (n : Nat) (p : Nat) (q : Nat) (K : Nat) : Nat :=
  ((List.range (K + 1)).filter (fun (j : Nat) => j % 2 == 1)).foldl
    (fun (acc : Nat) (j : Nat) => acc + besselTermScaled n p q K j) 0

theorem falsifierKillsCert :
    -- C2 (REP-SWAP) at beta = 1/2: unconditioned 1-plaq mean > 1/19
    (3072 + 96 + 1 : Nat) * 10000 > 10315 * 3072 ∧
    ((3072 + 96 + 1) * 500000 + 3072 : Nat) * 10000 < 10316 * 3072 * 500000 ∧
    (217 : Nat) * 100 > 113 * 192 ∧
    4 * (124 : Nat) ^ 4 * 10000 < 10 * 1000 ^ 4 ∧
    2 * (113 : Nat) ^ 2 * 10000 ^ 5 > 22542 * 100 ^ 2 * 10316 ^ 4 ∧
    59 * (10000 : Nat) ^ 2 * 100 < 222 * 25 * 10315 ^ 2 ∧
    126 * (19 : Nat) > 2220 ∧
    -- C3 (SCHUR-LOOP) at beta = 1/2: S_1(-3/2) < 416/1000, S_2(-3/2) > 292/1000 -> M_gen > 1
    besselEvenSum 1 3 2 6 * 1000 < 416 * besselDen 1 2 6 + besselOddSum 1 3 2 6 * 1000 ∧
    besselEvenSum 2 3 2 5 * 1000 > 292 * besselDen 2 2 5 + besselOddSum 2 3 2 5 * 1000 ∧
    3 * (292 : Nat) > 2 * 416 ∧
    -- C3 4D U(1) pole crossed: S_0(-3/2) < 0 at K = 6
    besselEvenSum 0 3 2 6 < besselOddSum 0 3 2 6 ∧
    -- C3 5D SU(2): S_1(-3) < 89/1000 (K=8), S_2(-3) > 154/1000 (K=7) -> M_gen(5D) > 3
    besselEvenSum 1 3 1 8 * 1000 < 89 * besselDen 1 1 8 + besselOddSum 1 3 1 8 * 1000 ∧
    besselEvenSum 2 3 1 7 * 1000 > 154 * besselDen 2 1 7 + besselOddSum 2 3 1 7 * 1000 ∧
    2 * (154 : Nat) > 3 * 89 ∧
    -- C4 (DECIM-4C) single-link at beta = 1/2: explicit R_e = 0 config gives alpha_link > 1
    (7 : Nat) ^ 2 * 1 < 2 * 5 ^ 2 ∧
    (17 : Nat) ^ 2 * 1 < 3 * 10 ^ 2 ∧
    60 * 5 + 2 * 7 + 17 + 6 * (5 : Nat) = 361 ∧
    361 * (12 : Nat) > 5 * 8 * 97 ∧
    -- C5 (SHEET-2D) raw-link at beta = 1/2: 3 * (1/2) > 1
    3 * (1 : Nat) > 2 := by
  decide

#print axioms fourDColouringCheck
#print axioms immersedFactorialCert
#print axioms selectivityAndBesselCert
#print axioms kpCertHalf
#print axioms kpCert55
#print axioms falsifierKillsCert

end NeutralMechCert
