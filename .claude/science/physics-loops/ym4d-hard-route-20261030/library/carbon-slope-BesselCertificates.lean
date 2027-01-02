/-
  BesselCertificates.lean
  Exact rational arithmetic certificates accompanying ./attack.md (Section 2, Theorem 2.1):
  1. SU(2) at beta = 27/10: 6-term truncated Bessel series bounds (with q_{1,6}(27/10) = 729/22400 < 1)
     prove r_1(27/10) > 5329/10000 and (27/10)*(1/r_* - r_*) - 3 < 2*(t + t^3/3 + t^5/5) <= log(1/r_*),
     hence g_1(27/10) < u_1(27/10).
  2. U(1) at beta = 11/10: 5-term truncated Bessel series bounds (with q_{1,5}(11/10) = 121/16800 < 1)
     prove r_0(11/10) < 4808/10000 and (11/10)*(1/r_cap - r_cap) - 1 > 2*(tu + tu^3/3 + tu^5/(5*(1 - tu^2))) >= log(1/r_cap),
     hence g_0(11/10) > u_0(11/10).
  3. U(1) at beta = 12/5: 6-term truncated Bessel series bounds (with q_{1,6}(12/5) = 9/350 < 1)
     prove r_0(12/5) < 7537/10000 and g_0(12/5) > (33/25) * u_0(12/5) > (9/8) * u_0(12/5).

  NOTE (lead): run through Lean 4.36.0 on 2026-12-25 after `decide` was changed to `decide +kernel`; all nine pass.
  All rational inequalities below were independently verified using exact arbitrary-precision
  rational arithmetic (Python `fractions.Fraction`).
-/

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

def powRat (x : Rat) : Nat → Rat
  | 0 => 1
  | n + 1 => x * powRat x n

def besselTerm (n k : Nat) (x : Rat) : Rat :=
  powRat (x / 2) (n + 2 * k) / ((fact k * fact (n + k) : Nat) : Rat)

def besselRatioCap (n K : Nat) (x : Rat) : Rat :=
  powRat (x / 2) 2 / (((K + 1) * (n + K + 1) : Nat) : Rat)

def besselLo : Nat → Rat → Nat → Rat
  | _, _, 0 => 0
  | n, x, k + 1 => besselLo n x k + besselTerm n k x

def besselHi (n : Nat) (x : Rat) (K : Nat) : Rat :=
  let q : Rat := besselRatioCap n K x
  besselLo n x K + besselTerm n K x / (1 - q)

-- 1. SU(2) certificate at beta = 27/10 (K = 6)
theorem su2_bessel_27_10_side_conditions :
    let b : Rat := 27 / 10
    let rStar : Rat := 5329 / 10000
    let t : Rat := (1 - rStar) / (1 + rStar)
    0 < besselRatioCap 1 6 b ∧ besselRatioCap 1 6 b < 1 ∧
      0 < besselHi 1 b 6 ∧ 0 < t ∧ t < 1 := by
  decide +kernel

theorem su2_bessel_27_10_r1_lower :
    let b : Rat := 27 / 10
    (5329 : Rat) / 10000 < besselLo 2 b 6 / besselHi 1 b 6 := by
  decide +kernel

theorem su2_bessel_27_10_defect_neg :
    let b : Rat := 27 / 10
    let rStar : Rat := 5329 / 10000
    let t : Rat := (1 - rStar) / (1 + rStar)
    b * (1 / rStar - rStar) - 3 < 2 * (t + powRat t 3 / 3 + powRat t 5 / 5) := by
  decide +kernel

-- 2. U(1) certificate at beta = 11/10 (K = 5)
theorem u1_bessel_11_10_side_conditions :
    let b : Rat := 11 / 10
    let rCap : Rat := 4808 / 10000
    let tu : Rat := (1 - rCap) / (1 + rCap)
    0 < besselRatioCap 1 5 b ∧ besselRatioCap 1 5 b < 1 ∧
      0 < besselLo 0 b 5 ∧ 0 < tu ∧ tu < 1 := by
  decide +kernel

theorem u1_bessel_11_10_r0_upper :
    let b : Rat := 11 / 10
    besselHi 1 b 5 / besselLo 0 b 5 < (4808 : Rat) / 10000 := by
  decide +kernel

theorem u1_bessel_11_10_defect_pos :
    let b : Rat := 11 / 10
    let rCap : Rat := 4808 / 10000
    let tu : Rat := (1 - rCap) / (1 + rCap)
    2 * (tu + powRat tu 3 / 3 + powRat tu 5 / (5 * (1 - powRat tu 2))) <
      b * (1 / rCap - rCap) - 1 := by
  decide +kernel

-- 3. U(1) certificate at beta = 12/5 (K = 6): g_0(12/5) / u_0(12/5) > 33/25 > 9/8
theorem u1_bessel_12_5_side_conditions :
    let b : Rat := 12 / 5
    let rCap : Rat := 7537 / 10000
    let tu : Rat := (1 - rCap) / (1 + rCap)
    0 < besselRatioCap 1 6 b ∧ besselRatioCap 1 6 b < 1 ∧
      0 < besselLo 0 b 6 ∧ 0 < tu ∧ tu < 1 := by
  decide +kernel

theorem u1_bessel_12_5_r0_upper :
    let b : Rat := 12 / 5
    besselHi 1 b 6 / besselLo 0 b 6 < (7537 : Rat) / 10000 := by
  decide +kernel

theorem u1_bessel_12_5_exceeds_33_25 :
    let b : Rat := 12 / 5
    let rCap : Rat := 7537 / 10000
    let tu : Rat := (1 - rCap) / (1 + rCap)
    let uHi : Rat := 2 * (tu + powRat tu 3 / 3 + powRat tu 5 / (5 * (1 - powRat tu 2)))
    (33 : Rat) / 25 * uHi < b * (1 / rCap - rCap) - 1 ∧ (9 : Rat) / 8 < (33 : Rat) / 25 := by
  decide +kernel

#print axioms su2_bessel_27_10_side_conditions
#print axioms su2_bessel_27_10_r1_lower
#print axioms su2_bessel_27_10_defect_neg
#print axioms u1_bessel_11_10_side_conditions
#print axioms u1_bessel_11_10_r0_upper
#print axioms u1_bessel_11_10_defect_pos
#print axioms u1_bessel_12_5_side_conditions
#print axioms u1_bessel_12_5_r0_upper
#print axioms u1_bessel_12_5_exceeds_33_25
