import Std

/-! Check 2529 (Claude Opus 5.5). Independent finite and polynomial checks for
LANE/library/plan-2524-D-astra63.md (row 2528). Written from the checker's own
derivations, not from the author's Dip.lean or Strip.lean. Every statement here is
algebra or arithmetic. No analytic limit, distribution, spectral or field statement
is checked by the kernel. -/

namespace Check2529

/-! ## 1. Curl contraction of the covariant spin-two projector (INPUT (1)).
Metric diag(1,-1,-1,-1), p = (E,k), lower indices p_0 = E, p_i = -k_i,
s = E^2 - |k|^2, n = |k|^2. Everything is multiplied by s:
  s*pi_00 = -n,  s*pi_0i = E k_i,  s*pi_ij = -s delta_ij - k_i k_j.
For spatial a,b:  6 s^2 Pi_{0a,0b} = 3 (s pi_00)(s pi_ab) + (s pi_0a)(s pi_0b).
Curl pair (i,j) reads  k_i^2 Pi_{0j,0j} - 2 k_i k_j Pi_{0i,0j} + k_j^2 Pi_{0i,0i}.
Claim: summed over the three pairs, 6 s^2 (...) = 6 s n^2, i.e. the curl measure
density is |k|^4 s against d rho, for every direction of k (not only k on an axis).
This is a different derivation from the author's rest-frame boost. -/

/-- 6 s^2 Pi_{0a,0a} (diagonal spatial entry), cleared entries. -/
def piDiag (E s n ka : Int) : Int := 3 * (-n) * (-s - ka * ka) + (E * ka) * (E * ka)

/-- 6 s^2 Pi_{0a,0b} (off-diagonal spatial entry, a /= b), cleared entries. -/
def piOff (E n ka kb : Int) : Int := 3 * (-n) * (-(ka * kb)) + (E * ka) * (E * kb)

/-- Curl pair (i,j) contraction of 6 s^2 Pi. -/
def pairTwo (E s n ki kj : Int) : Int :=
  ki * ki * piDiag E s n kj - 2 * ki * kj * piOff E n ki kj + kj * kj * piDiag E s n ki

/-- With n = |k|^2 (which is where s = E^2 - |k|^2 enters, through s*pi_00 = -n),
the three curl pairs sum to 6 s n^2: curl density |k|^4 s against d rho. -/
theorem curlSpinTwo (E s k1 k2 k3 : Int) :
    pairTwo E s (k1 * k1 + k2 * k2 + k3 * k3) k1 k2
      + pairTwo E s (k1 * k1 + k2 * k2 + k3 * k3) k1 k3
      + pairTwo E s (k1 * k1 + k2 * k2 + k3 * k3) k2 k3
      = 6 * s * (k1 * k1 + k2 * k2 + k3 * k3) * (k1 * k1 + k2 * k2 + k3 * k3) := by
  simp only [pairTwo, piDiag, piOff]
  grind
#print axioms curlSpinTwo

/-- The scalar structure pi pi and the null structure p p p p both give (0a,0b)
entries proportional to k_a k_b (diagonal included); the curl pair annihilates them. -/
theorem curlKillsLongitudinal (c ki kj : Int) :
    ki * ki * (c * kj * kj) - 2 * ki * kj * (c * ki * kj) + kj * kj * (c * ki * ki) = 0 := by
  grind
#print axioms curlKillsLongitudinal

/-- Time-time entry: 6 s^2 Pi_{00,00} = 6 (pi00^2 - pi00^2/3) s^2 = 4 n^2,
i.e. s^2 Pi_{00,00} = (2/3)|k|^4, the numerator INPUT line 20 uses for finiteness. -/
theorem timeTime (n : Int) : 6 * ((-n) * (-n)) - 2 * ((-n) * (-n)) = 4 * (n * n) := by
  grind
#print axioms timeTime

/-- Instances: k = (1,2,2), E = 5, s = 16 gives 6*16*81; k = (1,1,2), E = 3, s = 3
(s not a square) gives 6*3*36. -/
theorem curlInstances :
    pairTwo 5 16 9 1 2 + pairTwo 5 16 9 1 2 + pairTwo 5 16 9 2 2 = 6 * 16 * 81 ∧
    pairTwo 3 3 6 1 1 + pairTwo 3 3 6 1 2 + pairTwo 3 3 6 1 2 = 6 * 3 * 36 := by
  decide +kernel
#print axioms curlInstances

/-! ## 2. The positive-data counterexample of INPUT section 2.
Log units: X = x_j, L = log x_j, Y = x_{j+1} with 3Y = 4(X + 3L). -/

theorem counterexample (X L Y x : Int) (hY : 3 * Y = 4 * (X + 3 * L)) (hL : 0 ≤ L) :
    -- small masses: a_j^{-4} * m_{j+1}^3 has log  4X + 8L - 3Y = -4L
    (4 * X + 8 * L - 3 * Y = -4 * L) ∧
    -- geometric majorant: Y >= 4X/3
    (3 * Y ≥ 4 * X) ∧
    -- second range: for x >= X + 3L the reading at b = a has log 4x - 3Y >= 0
    (x ≥ X + 3 * L → 4 * x - 3 * Y ≥ 0) ∧
    -- coverage: 3(Y - (X + 3L)) = X + 3L, so the two ranges meet once X + 3L >= 3
    (3 * (Y - (X + 3 * L)) = X + 3 * L) := by
  omega
#print axioms counterexample

/-! ## 3. Contour algebra of INPUT (8), in the checker's own elimination.
S = sqrt(z^2+u^2) = al + i be, z = ta + i et, be = et q.
Real and imaginary parts of S^2 = z^2 + u^2: al^2 - be^2 = ta^2 + u^2 - et^2 and
al be = ta et. Claim: et * [(1 - q^2)(ta^2 + u^2 + et^2 q^2) - u^2] = 0. -/

theorem contourElimination (al ta et u q : Int)
    (hIm : al * (et * q) = ta * et)
    (hRe : al * al - (et * q) * (et * q) = ta * ta + u * u - et * et) :
    et * ((1 - q * q) * (ta * ta + u * u + et * et * (q * q)) - u * u) = 0 := by
  have key : et * ((1 - q * q) * (ta * ta + u * u + et * et * (q * q)) - u * u) =
      et * (q * q) * ((al * al - (et * q) * (et * q)) - (ta * ta + u * u - et * et))
        - (al * q + ta) * (al * (et * q) - ta * et) := by
    grind
  rw [key, hRe, hIm]
  simp
#print axioms contourElimination

/-- |Im S| <= et: with A = al^2, B = be^2, T = ta^2, E2 = et^2, U = u^2,
|S|^2 = |z^2+u^2| <= |z|^2 + u^2 and Re S^2 = T - E2 + U give B <= E2. -/
theorem imaginaryBound (A B T E2 U : Int) (hMod : A + B ≤ T + E2 + U)
    (hRe : A - B = T - E2 + U) : B ≤ E2 := by
  omega
#print axioms imaginaryBound

/-! ## 4. Radial identities of INPUT (25), checker's own form.
Radial Laplacian in R^4: f'' + 3 f'/r. With Z'' + 3Z'/r = Z (cleared: r Z'' + 3 Z' = r Z),
r^3 Z [ (Zm)'' + 3 (Zm)'/r - Zm ] = (r^3 Z^2 m')', both sides multiplied by r. -/

theorem radialReduction (r Z Zd Zdd m md mdd : Int) (hZ : r * Zdd + 3 * Zd = r * Z) :
    r ^ 3 * Z * (r * (Zdd * m + 2 * Zd * md + Z * mdd) + 3 * (Zd * m + Z * md) - r * Z * m) =
      r * (3 * r ^ 2 * Z ^ 2 * md + 2 * r ^ 3 * Z * Zd * md + r ^ 3 * Z ^ 2 * mdd) := by
  have e : r ^ 3 * Z * (r * (Zdd * m + 2 * Zd * md + Z * mdd) + 3 * (Zd * m + Z * md) - r * Z * m)
      = r ^ 3 * Z * m * (r * Zdd + 3 * Zd - r * Z)
        + r * (3 * r ^ 2 * Z ^ 2 * md + 2 * r ^ 3 * Z * Zd * md + r ^ 3 * Z ^ 2 * mdd) := by
    grind
  rw [e, hZ]
  simp
#print axioms radialReduction

/-- Mass identity: M = r Z' solves (Delta - 1) M = 2 Z. Uses the derivative of the
radial equation, r Z''' = Z + r Z' - 4 Z''. Both sides multiplied by r. -/
theorem radialMass (r Z Zd Zdd Zddd : Int) (h1 : r * Zdd + 3 * Zd = r * Z)
    (h2 : r * Zddd = Z + r * Zd - 4 * Zdd) :
    r * (2 * Zdd + r * Zddd) + 3 * (Zd + r * Zdd) - r * (r * Zd) = 2 * r * Z := by
  have e : r * (2 * Zdd + r * Zddd) + 3 * (Zd + r * Zdd) - r * (r * Zd)
      = r * (r * Zddd) + 5 * r * Zdd + 3 * Zd - r * r * Zd := by grind
  rw [e]
  have e2 : r * (r * Zddd) = r * (Z + r * Zd - 4 * Zdd) := by rw [h2]
  rw [e2]
  have e3 : r * (Z + r * Zd - 4 * Zdd) + 5 * r * Zdd + 3 * Zd - r * r * Zd
      = r * Z + (r * Zdd + 3 * Zd) := by grind
  rw [e3, h1]
  grind
#print axioms radialMass

/-! ## 5. Exponent bookkeeping of INPUT section 4 versus PLAN section 5.8.
INPUT needs 0 < beta < alpha < 1, sigma > 1 with sigma m < beta lambda: possible iff
lambda > m. PLAN needed zeta, sigma > 1 with (zeta + sigma) m < lambda: iff lambda > 2m.
Instance at M = 5 (m = 10), lambda = 11: allowed for INPUT, not for PLAN. -/

theorem exponentInstance :
    let m : Rat := 10
    let lam : Rat := 11
    let beta : Rat := 21 / 22
    let alpha : Rat := 43 / 44
    let sigma : Rat := 451 / 440
    0 < beta ∧ beta < alpha ∧ alpha < 1 ∧ 1 < sigma ∧ sigma * m < beta * lam ∧
      lam < 2 * m := by
  decide +kernel
#print axioms exponentInstance

/-- The general choice: for 0 < m < lam put beta = (1 + m/lam)/2, sigma = (1 + beta lam/m)/2.
Cleared form: with B = beta*lam and S = sigma*m, B = (lam + m)/2 and S = (m + B)/2,
so S < B and S > m (positivity of m is not needed for these three inequalities). -/
theorem exponentGeneral (m lam B S : Int) (hl : m < lam)
    (hB : 2 * B = lam + m) (hS : 2 * S = m + B) : S < B ∧ m < S ∧ B < lam := by
  omega
#print axioms exponentGeneral

/-- Index inequality used in INPUT (12): (l+1)(n-l+1) = (n+1) + l(n-l). -/
theorem indexIdentity (n l : Int) : (l + 1) * (n - l + 1) = (n + 1) + l * (n - l) := by
  grind
#print axioms indexIdentity

/-! ## 6. Gain ratios of INPUT (15) and (21). -/

theorem gainRatios :
    (1 : Rat) - 1 / 2 ^ 6 = 63 / 64 ∧ (2 : Rat) ^ 10 * (1 / 2 ^ 6) = 16 ∧
      (1 : Rat) - 1 / 2 ^ 10 = 1023 / 1024 ∧ (63 : Rat) / 64 < 1023 / 1024 := by
  decide +kernel
#print axioms gainRatios

/-! ## 7. Interpolation identity (9) at one nontrivial frequency scale Z = 2.
Nodes x_i = 1/z_i, z_i = Z (19+i)/19, i = 0..18. With Lagrange weights l_i(1),
the weights c_i = x_i^9 l_i(1) reproduce h(1) for every Laurent monomial x^k,
-9 <= k <= 9. Checked as: sum_i l_i(1) x_i^j = 1 for j = 0..18. -/

def nodes : List Rat := (List.range 19).map (fun i : Nat => (19 : Rat) / (2 * (19 + (i : Rat))))

def lagrangeAtOne (xs : List Rat) (i : Nat) : Rat :=
  ((List.range xs.length).filter (fun k => k != i)).foldl
    (fun acc k => acc * (1 - xs.getD k 0) / (xs.getD i 0 - xs.getD k 0)) 1

def reproduces (xs : List Rat) (j : Nat) : Bool :=
  ((List.range xs.length).foldl
    (fun acc i => acc + lagrangeAtOne xs i * (xs.getD i 0) ^ j) 0) == 1

theorem interpolationExact :
    ((List.range 19).all (fun j => reproduces nodes j)) = true := by
  decide +kernel
#print axioms interpolationExact

end Check2529
