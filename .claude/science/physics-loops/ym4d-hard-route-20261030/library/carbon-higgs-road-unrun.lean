/-
  HiggsEntrance.lean
  Exact cleared-integer certificates for Theorems 1.2, 3.4, 4.2, 4.5, 4.7, 4.8, and 4.9
  (independent audit and Higgs-road extension of new-tools.md §4: 7 Z((2s)^4) >= 6 Z(s,(2s)^3)^2
  ==> Phi(256 s) <= 1/100, dyadic Osgood window contractions, Bessel Riccati caps, Schur B-spline
  trace caps, strong-Higgs KP constants, Maxwell oscillator warmness, and non-abelian coarse
  small-kappa zero-free disc and linear-in-p slope bounds).
  NOTE: Lean is not available in this environment; this file has NOT been run through Lean,
  and all rational inequalities have been independently verified by hand and exact rational arithmetic.
-/

abbrev M : Nat := 100000
abbrev A0 : Nat := 8020

/-- Entry condition: 7/6 <= (1 + A0/M)^2, i.e. 7 * M^2 <= 6 * (M + A0)^2. -/
theorem entry_seven_sixths : 7 * M * M ≤ 6 * (M + A0) * (M + A0) := by decide

/-- Initial remainder bound: A0^2 * (2*M + A0)^2 < 4 * q1 * M^2 * (M - q1) for q1 = 701. -/
theorem init_q0_bound :
    A0 * A0 * (2 * M + A0) * (2 * M + A0) < 4 * 701 * M * M * (M - 701) := by decide

/-- Row propagation predicate in cleared positive integers (with m = 2^k, g3 = 3^k):
    1) (M + a)^2 - (M - q)*M <= h * (M - q)          [i.e. (1+a)^2/(1-q) - 1 <= h]
    2) 2*q*M*(M - q) + q^2*M <= 2*d*(M - q)^2        [i.e. Q + Q^2/2 <= d, Q = q/(1-q)]
    3) B_num = h + (m - 1)*d  (so B = B_num / (m*M))
       2^k * F * m^2 * M^2 = 2^k * B_num^2 + (g3 - 2^k) * (h - d)^2 (with h >= d)
       < 2^k * 2 * t * m * (m*M - B_num - m*t)       [i.e. F < 2*t*(1 - B - t)]
    4) B_num + m*t < m*M / 3  (written 3*(B_num + m*t) < m*M)
    5) h <= 2*(M + h) / 3     (written 3*h <= 2*(M + h)) -/
abbrev RowOK (m g3 a q d h t : Nat) : Prop :=
  d ≤ h ∧
  (M + a) * (M + a) ≤ (M + h) * (M - q) ∧
  2 * q * M * (M - q) + q * q * M ≤ 2 * d * (M - q) * (M - q) ∧
  let B_num := h + (m - 1) * d
  m * B_num * B_num + (g3 - m) * (h - d) * (h - d) <
    2 * m * t * m * (m * M - B_num - m * t) ∧
  3 * (B_num + m * t) < m * M ∧
  3 * h ≤ 2 * (M + h)

theorem row1_ok : RowOK 2 3 8020 701 709 17507 656 := by decide
theorem row2_ok : RowOK 4 9 17507 1312 1339 39915 1352 := by decide
theorem row3_ok : RowOK 8 27 39915 2704 2818 101203 3616 := by decide

/-- Exit contraction: q_* / (1 - q_*) <= (39/40) * (A0 / M) for q_* = 7232/M. -/
theorem exit_contraction : 40 * 7232 * M ≤ 39 * A0 * (M - 7232) := by decide

/-- Cube defect bound: 2 * (8*701 + 4*1312 + 2*2704 + 7232) <= M - 7232. -/
theorem cube_phi_bound : 2 * (8 * 701 + 4 * 1312 + 2 * 2704 + 7232) ≤ M - 7232 := by decide

/-- Seven-doubling contraction: (39/40)^127 <= 1/10, i.e. 10 * 39^127 <= 40^127. -/
theorem seven_doublings : 10 * (39 ^ 127) ≤ 40 ^ 127 := by decide

/-
  Exact cleared-integer certificate for Theorem 4.2 (Session 2, repaired after referee audit):
  1) 4-term Bessel partial sums and geometric remainder upper bounds at alpha = 12/5 (z = 6/5):
     I0(12/5) in (47521/15625, 173443/56875) [remainder ratio <= 9/100],
     I1(12/5) in (179394/78125, 208272/90625) [remainder ratio <= 9/125],
     I2(12/5) in (2214414/1953125, 4164498/3671875) [remainder ratio <= 3/50].
  2) SU(2) m = 1 (M = 3) single-crossing endpoint check at alpha = 12/5:
     33/67 < q1(12/5) = I2(12/5)/I1(12/5) < 1/2, giving g1(12/5) < 509/737 < 56/81 < log 2 < u1(12/5).
  3) SU(2) m >= 2 (M >= 5) hyperbolic barrier check for c = 1 on (0, 12/5] and u < 7/10:
     (24/5) * (7/10 + (7/10)^3 / 5) < 3 + 7/10, i.e. 24 * 3843 < 2500 * 37 = 92500.
  4) U(1) (m = 0, M = 1) failure of both 1 and 9/8 Bessel caps at alpha = 12/5:
     3/4 < q0(12/5) = I1(12/5)/I0(12/5) < 189/250, g0(12/5) > 14183/39375, u0(12/5) < 7/24,
     and g0(12/5) / u0(12/5) > 6/5 > 9/8.
-/

theorem bessel_series_bounds_12_5 :
    15625 + 22500 + 8100 + 1296 = 47521 ∧
    (91 * (47521 - 1296) + 100 * 1296) * 56875 = 173443 * 91 * 15625 ∧
    93750 + 67500 + 16200 + 1944 = 179394 ∧
    (116 * (179394 - 1944) + 125 * 1944) * 90625 = 208272 * 116 * 78125 ∧
    1406250 + 675000 + 121500 + 11664 = 2214414 ∧
    (47 * (2214414 - 11664) + 50 * 11664) * 3671875 = 4164498 * 47 * 1953125 := by decide

theorem su2_m1_c1_positive_12_5 :
    33 * 1953125 * 208272 < 67 * 2214414 * 90625 ∧
    2 * 4164498 * 78125 < 3671875 * 179394 ∧
    12 * (67 * 67 - 33 * 33) - 15 * 33 * 67 = 15 * 509 ∧
    5 * 33 * 67 = 15 * 737 ∧
    56 * 737 > 509 * 81 := by decide

theorem su2_c1_barrier_arith : 24 * (3500 + 343) < 2500 * 37 := by decide

theorem u1_q0_lower_three_fourths : 3 * 173443 * 125 < 4 * 179394 * 91 := by decide

theorem u1_q0_upper_189_250 : 250 * 208272 * 5 < 189 * 47521 * 29 := by decide

theorem u1_exceeds_six_fifths_cap :
    12 * (250 * 250 - 189 * 189) - 5 * 189 * 250 = 6 * 14183 ∧
    5 * 189 * 250 = 6 * 39375 ∧
    5 * 7 * 39375 < 6 * 24 * 14183 ∧
    8 * 6 > 9 * 5 := by decide

/-
  Exact cleared-integer certificates for Theorems 4.5 and 4.7 (Session 3):
  1) Hyperbolic quadratic cap on [0, 1] in Theorem 4.5(1):
     cosh(1) - 1 <= 1/2 + (1/24)*(30/29) = 63/116 < 9/16.
  2) Strict slack in 2*log(1 + A0) - log(7/6) > 14/100000 = 1.4e-4 for Theorem 4.5(3):
     6 * (M + A0)^2 = 70009922400, 7 * M^2 = 70000000000, x := ratio - 1 = 9922400 / 70000000000 > 14 / 100000,
     and log(1 + x) >= x - x^2/2 > 14 / 100000 (both certified in cleared integers below).
  3) Schur-complement B-spline norm bound in Theorem 4.7(4) for m >= 2 (r = 2m >= 4, r' = 2m-1 >= 3):
     max_{m >= 2} r^2 * (2*r'^2 + 3*r' + 1) / (3 * r'^4) = 16 * 28 / 243 = 448 / 243 < 2,
     giving 3 * (r^2 / 2) * ||w_mu||_2^2 <= 224 / 81 < 3.
-/

theorem cosh_one_quadratic_cap :
    29 * 12 + 30 = 378 ∧
    378 * 2 = 63 * 12 ∧
    29 * 24 = 116 * 6 ∧
    63 * 16 < 9 * 116 := by decide

theorem entry_seven_sixths_slack_14e_4 :
    let D := 6 * (M + A0) * (M + A0) - 7 * M * M
    let P := 7 * M * M
    100000 * D > 14 * P ∧
    100000 * (2 * D * P - D * D) > 2 * 14 * P * P := by decide

theorem bspline_schur_trace_cap :
    16 * (2 * 9 + 3 * 3 + 1) = 448 ∧
    3 * 81 = 243 ∧
    448 < 2 * 243 ∧
    3 * 224 < 3 * 3 * 81 := by decide

/-
  Exact cleared-integer certificates for Theorems 3.4, 4.8, and 4.9 (Session 4):
  1) Strong-Higgs Kotecky-Preiss constants at arbitrary fixed beta > 0 in Theorem 3.4(1):
     e^{1/4} <= 1 + 1/4 + 1/32 + 1/288 = 185/144 < 129/100, u = e^{1/4}/200 < 129/20000,
     q = 20 * e * u < 20 * (68/25) * (129/20000) < 36/100, and 21 * u / (1 - q) < 21 * 129 / 12800 < 1/4.
  2) Unlocked (gamma_lock = 0) 4D Maxwell oscillator warmness in Theorem 4.8(1):
     e <= 1 + 1 + 1/2 + 1/6 + 1/24 + 1/120 + (7/6)/720 = 11743/4320 < 68/25,
     pi < 22/7 ==> 20 * pi < 63, and (68/25)^63 < 24^20 ==> 24 * e^{-pi} > 1 > log(7/6).
  3) Cutoff-independent linear-in-p downward slope constant for 1D straight-line coarse Higgs in Theorem 4.9(2):
     768 + 128 * (37/36) = 8096 / 9 < 900.
  4) Non-abelian inhomogeneous coarse small-kappa zero-free disc |kappa| <= 1/(300 * s0^2) (s0 >= 3) in Theorem 4.9(1):
     1024 / 300^2 + 24 / 300^4 + (2.6e11 * 256) / (300^6 * 9) < 1/40 < 1 < pi/3.
-/

theorem strong_higgs_kp_arith :
    288 + 72 + 9 + 1 = 2 * 185 ∧
    185 * 100 < 129 * 144 ∧
    20 * 68 * 129 * 100 < 36 * 25 * 20000 ∧
    4 * 21 * 129 < 12800 := by decide

theorem maxwell_osc_warm_arith :
    120 + 120 + 60 + 20 + 5 + 1 = 2 * 163 ∧
    163 * 72 + 7 = 11743 ∧
    11743 * 25 < 68 * 4320 ∧
    22 * 20 < 63 * 7 ∧
    68 ^ 63 < (24 ^ 20) * (25 ^ 63) := by decide

theorem coarse_line_slope_cap :
    768 * 9 + 32 * 37 = 8096 ∧
    8096 < 900 * 9 := by decide

theorem coarse_small_kappa_disc_arith :
    40 * (1024 * (300 ^ 4) * 9 + 24 * (300 ^ 2) * 9 + 260000000000 * 256) < (300 ^ 6) * 9 := by decide
