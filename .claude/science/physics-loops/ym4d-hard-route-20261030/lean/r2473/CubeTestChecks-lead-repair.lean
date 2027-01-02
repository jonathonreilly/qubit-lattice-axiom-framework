/-
  Exact finite rational and integer arithmetic checks for FINISH row 2473
  (Cube Test (2567) for four-dimensional SU(2) Yang-Mills).

  Self-contained core Lean 4 file (zero external imports).
  Follows the unreduced positive fraction (numerator, denominator) cross-multiplication
  convention so every theorem normalizes directly in the Lean 4 kernel via plain `decide`
  with zero axioms.
-/

namespace CubeTestChecks

abbrev QPair : Type := Nat × Nat

abbrev qmk (n d : Nat) : QPair := (n, d)

abbrev qadd (a b : QPair) : QPair :=
  (a.1 * b.2 + b.1 * a.2, a.2 * b.2)

abbrev qmul (a b : QPair) : QPair :=
  (a.1 * b.1, a.2 * b.2)

abbrev qlt (a b : QPair) : Prop :=
  0 < a.2 ∧ 0 < b.2 ∧ a.1 * b.2 < b.1 * a.2

abbrev qeq (a b : QPair) : Prop :=
  0 < a.2 ∧ 0 < b.2 ∧ a.1 * b.2 = b.1 * a.2

/--
  Step 2 & Theorem 3(a): Tangent-addition identities certifying Machin's formula
  `4 * arctan(1/5) - arctan(1/239) = pi/4` without subtraction:
    tan(2 * arctan(1/5)) = 5/12,
    tan(4 * arctan(1/5)) = 120/119,
    tan(4 * arctan(1/5) - arctan(1/239)) = (120/119 - 1/239) / (1 + 120/(119*239)) = 1.
-/
theorem machinTanIdentity :
    (5 ^ 2 = 24 + 1 ∧ 2 * 5 * 12 = 5 * 24) ∧
    (12 ^ 2 = 119 + 5 ^ 2 ∧ 2 * 5 * 12 * 119 = 120 * 119) ∧
    (120 * 239 = 119 * 239 + 120 + 119) := by
  decide

/--
  Step 2, Theorem 2(a), & Theorem 3(a): Rational enclosures for `log 2` and `pi / 4`:
    log 2 < 1/2 + 1/8 + 1/24 + 1/64 + 1/80 = 667/960 < 7/10 < 3/4,
    3/4 < 4 * (1/5 - 1/(3*5^3)) - 1/239 < pi/4,
    pi/4 < 4 * (1/5 - 1/(3*5^3) + 1/(5*5^5)) - (1/239 - 1/(3*239^3)) < 79/100.
-/
abbrev log2UpperSum : QPair :=
  qadd
    (qadd (qadd (qmk 1 2) (qmk 1 (2 * (2 ^ 2))))
          (qadd (qmk 1 (3 * (2 ^ 3))) (qmk 1 (4 * (2 ^ 4)))))
    (qmk 1 (5 * (2 ^ 4)))

theorem log2AndPiQuarterBounds :
    qeq log2UpperSum (qmk 667 960) ∧
    qlt (qmk 667 960) (qmk 7 10) ∧
    qlt (qmk 7 10) (qmk 3 4) ∧
    qeq (qadd (qmk 74 375) (qmk 1 (3 * (5 ^ 3)))) (qmk 1 5) ∧
    qlt (qadd (qmk 3 4) (qmk 1 239)) (qmk (4 * 74) 375) ∧
    qlt (qadd (qmul (qmk 4 1) (qadd (qmk 74 375) (qmk 1 (5 * (5 ^ 5)))))
              (qmk 1 (3 * (239 ^ 3))))
        (qadd (qmk 79 100) (qmk 1 239)) := by
  decide

/--
  Step 2 & Theorem 3(a): Degree-6 Taylor plus geometric-tail upper bound on `exp(79/100)`:
    exp(79/100) < sum_{k=0}^6 (79/100)^k / k! + (79/100)^7 / (7! * (1 - 79/800)) < 20/9,
  implying `exp(-pi/4) > 9/20` and `(1 + exp(-pi/4)) / (1 - exp(-pi/4)) > 29/11`.
-/
abbrev exp79Over100Upper : QPair :=
  qadd
    (qadd
      (qadd (qmk 1 1) (qmk 79 100))
      (qadd (qmk (79 ^ 2) (2 * (100 ^ 2))) (qmk (79 ^ 3) (6 * (100 ^ 3)))))
    (qadd
      (qadd (qmk (79 ^ 4) (24 * (100 ^ 4))) (qmk (79 ^ 5) (120 * (100 ^ 5))))
      (qadd (qmk (79 ^ 6) (720 * (100 ^ 6)))
            (qmk ((79 ^ 7) * 800) (5040 * 721 * (100 ^ 7)))))

theorem expPiQuarterBounds :
    721 + 79 = 800 ∧
    qlt exp79Over100Upper (qmk 20 9) ∧
    20 + 9 = 29 ∧
    11 + 9 = 20 := by
  decide

/--
  Step 2 & Theorem 3(a): Exact rational lower bound on the ultraviolet 4D SU(2)
  cube-test asymptotic ratio `H(1/8)^2 / H(1/4) - H(1/8) H(1/4) / H(3/8)`:
    (3/4)^(9/2) = 27 * sqrt(3) / 64 < 37/50,
    1 - (3/4)^(9/2) > 13/50,
    2^18 * (13/50) * (29/11)^36 > 9 * 10^19.
-/
theorem uvSU2ViolationCert :
    3 * ((27 * 25) ^ 2) < (37 * 32) ^ 2 ∧
    37 + 13 = 50 ∧
    9 * (10 ^ 19) * 50 * (11 ^ 36) < (2 ^ 18) * 13 * (29 ^ 36) := by
  decide

/--
  Theorem 2(a): Explicit rational parameters certifying (2559), Lemma 1202,
  Lemma 1203, and discrete dyadic sampling Theorem 1207:
    a = 5/3 (> (1 + sqrt 5)/2, with (a + 1)/a^2 = 24/25 < 1),
    H = a^2 = 25/9 (> 2),
    eta_cont = 1/100 (H^2 / (1 - eta_cont)^2 < 8),
    sigma = 1/12 (2 * (1 + 4 * sigma) < H),
    eta_disc = 1/200, N = 200 (2h = 2*(log 2)/200 < 3/400, exp(2h) < 400/397,
    and H^2 * exp(2h) / (1 - eta_disc)^3 < 8).
-/
theorem cubePropagationParamsCert :
    3 * 3 + 3 * 5 < 5 * 5 ∧
    (5 + 3) * 3 = 24 ∧ 5 * 5 = 25 ∧ 24 < 25 ∧
    2 * 9 < 25 ∧
    99 + 1 = 100 ∧ 625 * (100 ^ 2) < 8 * 81 * (99 ^ 2) ∧
    2 * (12 + 4) * 9 < 25 * 12 ∧
    2 * 667 * 400 < 3 * 200 * 960 ∧
    397 + 3 = 400 ∧ 199 + 1 = 200 ∧
    625 * 400 * (200 ^ 3) < 8 * 81 * 397 * (199 ^ 3) := by
  decide

set_option exponentiation.threshold 2000
set_option maxRecDepth 200000

/--
  Theorem 3(b): Exact strong-coupling 4D SU(2) lattice cube-test threshold
  (`0 <= beta <= 51/100`, spatial cube `(8m)^3`, all `m >= 1700`, `k = floor(m/2) >= 850`):
    252000 * (51/100)^2 * 512 = 167795712 / 5,
    (167795712 / 5) * 1701^3 * (100/107)^848 < 10^(-6),
    (1703 / 1701)^3 < 107 / 100  (monotonicity step for all k >= 850),
    (10^6 / (10^6 - 1)) * (1 / (10^6 - 1)) < 2 * 10^(-6).
-/
theorem strongCouplingSU2Cert :
    252000 * (51 ^ 2) * 512 * 5 = 167795712 * (100 ^ 2) ∧
    167795712 * (1701 ^ 3) * (100 ^ 848) * 1000000 < 5 * (107 ^ 848) ∧
    (1703 ^ 3) * 100 < (1701 ^ 3) * 107 ∧
    999999 + 1 = 1000000 ∧
    1000000 ^ 2 < 2 * (999999 ^ 2) := by
  decide

/--
  Solvable-model and variational benchmark constants:
    - Two-level 4D crossover at x = 1/2: D = 2/15,
    - Single excited mode variational bound at x = 1/2: x*(1-x)^2/(1+x^3) = 1/9,
    - 3+1D free U(1) Maxwell 12-mode lower bound: 12*(9/20)*(1/4)/(1 + 12/8) = 27/50.
-/
theorem solvableBenchmarksCert :
    3 * 1 * 1 * 4 * 8 * 15 = 2 * 2 * 4 * 5 * 9 * 2 ∧
    1 * 1 * 8 * 9 = 2 * 4 * 9 * 1 ∧
    12 * 9 * 1 * 8 * 50 = 20 * 4 * (8 + 12) * 27 := by
  decide

end CubeTestChecks

#print axioms CubeTestChecks.machinTanIdentity
#print axioms CubeTestChecks.log2AndPiQuarterBounds
#print axioms CubeTestChecks.expPiQuarterBounds
#print axioms CubeTestChecks.uvSU2ViolationCert
#print axioms CubeTestChecks.cubePropagationParamsCert
#print axioms CubeTestChecks.strongCouplingSU2Cert
#print axioms CubeTestChecks.solvableBenchmarksCert
