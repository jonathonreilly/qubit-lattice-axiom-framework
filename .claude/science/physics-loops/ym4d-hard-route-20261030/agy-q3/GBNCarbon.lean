import Init

/-! Algebraic identities, Sum-of-Squares certificates, quaternion Casimir
eigenvalues, and closed rational decisions for `library/gap-gbn-carbon.md` (Q3).

Intended replay environment: Lean 4.36.0 (`import Init` only; no `native_decide`).
Universal polynomial and quaternion identities are proved over any commutative
ring `[Lean.Grind.CommRing R]` via `grind`. Closed rational comparisons and
truncated Bessel bounds reduce in the Lean kernel via `decide +kernel`.
Not called Lean-checked until replayed by the lead.
-/
namespace GBNCarbon
set_option Elab.async false
set_option maxHeartbeats 0
set_option maxRecDepth 100000

section UniversalAlgebra

variable {R : Type} [Lean.Grind.CommRing R]

/-! ### 1. Degree-2 rational curl-Stein vector field V^(2) on tilted S^3 -/

def steinD (k : R) : R := 60 + 6 * k^2
def steinDP (k s : R) : R := -(20 + k^2) + 5 * k * s - k^2 * s^2
def steinDP' (k s : R) : R := 5 * k - 2 * k^2 * s
def steinDA (k s : R) : R := -(20 + k^2) + k * s
def steinDA' (k : R) : R := k
def steinDC (k s : R) : R := 4 * k - k^2 * s
def steinDC' (k : R) : R := -k^2

theorem stein_par_div (k s : R) :
    steinD k * s - ((1 - s^2) * steinDP' k s + (-3 * s + k * (1 - s^2)) * steinDP k s) =
      15 * k + k^3 - k^3 * s^4 := by
  simp only [steinD, steinDP, steinDP']
  grind

theorem stein_perp_div (k s : R) :
    steinD k - (-(s * steinDA' k + (3 + k * s) * steinDA k s) +
      (1 - s^2) * steinDC' k + (-4 * s + k * (1 - s^2)) * steinDC k s) =
      -k^3 * s^3 := by
  simp only [steinD, steinDA, steinDA', steinDC, steinDC']
  grind

/-! ### 2. Positivstellensatz / SOS certificates for ||S_op^(2)||_op <= 17/50 and |v_rat^(2)| <= rho_2 -/

theorem stein_piece1_sos (k : R) :
    52 * (17 * (60 + 6 * k^2) - 50 * (20 + k + k^2)) =
      (52 * k - 25)^2 + 415 := by
  grind

theorem stein_num2_expand (k s : R) :
    -s * steinDA k s + (1 - s^2) * steinDC k s =
      4 * k + 20 * s - 5 * k * s^2 + k^2 * s^3 := by
  simp only [steinDA, steinDC]
  grind

theorem stein_norm_poly (k s : R) :
    (1 - s^2) * (steinDP k s)^2 + (-s * steinDA k s + (1 - s^2) * steinDC k s)^2 =
      400 - 40 * k * s + 56 * k^2 - 15 * k^2 * s^2 - 10 * k^3 * s +
        8 * k^3 * s^3 + k^4 + k^4 * s^2 - k^4 * s^4 := by
  simp only [steinDP, steinDA, steinDC]
  grind

theorem cubic_s_sos (s : R) :
    6 + 10 * s - 8 * s^3 = 2 * (1 - s) * (2 * s + 1)^2 + 4 * (1 + s) := by
  grind

theorem quartic_s_sos (k s : R) :
    4 * (k^4 + k^4 * s^2 - k^4 * s^4) = 5 * k^4 - k^4 * (2 * s^2 - 1)^2 := by
  grind

theorem linear_quad_split (k s : R) :
    (40 * k - 15 * k^2) - (-40 * k * s - 15 * k^2 * s^2) =
      k * (1 + s) * (40 - 15 * k * (1 - s)) := by
  grind

theorem stein_case1_sos (k : R) :
    1156 * (60 + 6 * k^2)^2 -
      (4000000 + 400000 * k + 410000 * k^2 + 60000 * k^3 + 12500 * k^4) =
      (615 * k - 320)^2 + (40 * k - 80)^2 + (150 * k^2 - 200 * k)^2 +
        52800 + 2495 * k^2 + 6616 * k^4 := by
  grind

theorem stein_case2_shift (t : R) :
    let k3 := 4 + 3 * t
    1156 * (540 + 6 * k3^2)^2 -
      (324000000 + 10800000 * k3 + 5040000 * k3^2 + 180000 * k3^3 + 12500 * k3^4) =
      5037376 + 22862208 * t + 27774144 * t^2 + 7718112 * t^3 + 2358396 * t^4 := by
  simp only
  grind

theorem stein_rem_norm_sos (k s : R) :
    ((15 + k^2) * k)^2 - ((15 + k^2)^2 * k^2 - 2 * (15 + k^2) * k^4 * s^4 + k^6 * s^6) =
      k^4 * s^4 * (30 + k^2 * (2 - s^2)) := by
  grind

/-! ### 3. Quaternion Casimir identities for the factored 2-step score corrector u^(2) -/

structure Quaternion (R : Type) where
  re : R
  x : R
  y : R
  z : R

def mul (a b : Quaternion R) : Quaternion R :=
  ⟨a.re * b.re - a.x * b.x - a.y * b.y - a.z * b.z,
   a.re * b.x + a.x * b.re + a.y * b.z - a.z * b.y,
   a.re * b.y + a.y * b.re + a.z * b.x - a.x * b.z,
   a.re * b.z + a.z * b.re + a.x * b.y - a.y * b.x⟩

def conj (a : Quaternion R) : Quaternion R := ⟨a.re, -a.x, -a.y, -a.z⟩

def dot (a b : Quaternion R) : R :=
  a.re * b.re + a.x * b.x + a.y * b.y + a.z * b.z

def normSq (a : Quaternion R) : R :=
  a.re^2 + a.x^2 + a.y^2 + a.z^2

def tau1 : Quaternion R := ⟨0, 1, 0, 0⟩
def tau2 : Quaternion R := ⟨0, 0, 1, 0⟩
def tau3 : Quaternion R := ⟨0, 0, 0, 1⟩

theorem single_edge_quad (x w v : Quaternion R) :
    (dot x (mul tau1 w) * dot v (mul tau1 w) + dot x (mul w tau1) * dot v (mul w tau1)) +
    (dot x (mul tau2 w) * dot v (mul tau2 w) + dot x (mul w tau2) * dot v (mul w tau2)) +
    (dot x (mul tau3 w) * dot v (mul tau3 w) + dot x (mul w tau3) * dot v (mul w tau3)) =
      2 * normSq w * dot x v - 2 * dot x w * dot v w := by
  simp only [mul, dot, normSq, tau1, tau2, tau3]
  grind

theorem single_edge_casimir_16 (x w v : Quaternion R) :
    let p := dot x w * dot v w
    ((2 * p - 2 * dot x (mul tau1 w) * dot v (mul tau1 w)) +
     (2 * p - 2 * dot x (mul w tau1) * dot v (mul w tau1))) +
    ((2 * p - 2 * dot x (mul tau2 w) * dot v (mul tau2 w)) +
     (2 * p - 2 * dot x (mul w tau2) * dot v (mul w tau2))) +
    ((2 * p - 2 * dot x (mul tau3 w) * dot v (mul tau3 w)) +
     (2 * p - 2 * dot x (mul w tau3) * dot v (mul w tau3))) =
      16 * p - 4 * normSq w * dot x v := by
  simp only [mul, dot, normSq, tau1, tau2, tau3]
  grind

theorem two_edge_decomp (x1 w1 v2 w2 : Quaternion R) :
    dot x1 (mul tau1 w1) * dot v2 (mul tau1 w2) +
    dot x1 (mul tau2 w1) * dot v2 (mul tau2 w2) +
    dot x1 (mul tau3 w1) * dot v2 (mul tau3 w2) =
      dot (mul (conj x1) v2) (mul (conj w1) w2) - dot x1 w1 * dot v2 w2 := by
  simp only [mul, conj, dot, tau1, tau2, tau3]
  grind

theorem two_edge_spin0_invariance (x1 w1 v2 w2 g : Quaternion R) :
    dot (mul (conj x1) v2) (mul (conj (mul g w1)) (mul g w2)) =
      normSq g * dot (mul (conj x1) v2) (mul (conj w1) w2) := by
  simp only [mul, conj, dot, normSq]
  grind

theorem two_edge_casimir_8 (x1 w1 v2 w2 : Quaternion R) :
    let t0 := dot (mul (conj x1) v2) (mul (conj w1) w2)
    let tp := dot x1 w1 * dot v2 w2
    let negLap :=
      (2 * tp - 2 * dot x1 (mul tau1 w1) * dot v2 (mul tau1 w2)) +
      (2 * tp - 2 * dot x1 (mul tau2 w1) * dot v2 (mul tau2 w2)) +
      (2 * tp - 2 * dot x1 (mul tau3 w1) * dot v2 (mul tau3 w2))
    4 * negLap = 8 * (4 * tp - t0) := by
  simp only [mul, conj, dot, tau1, tau2, tau3]
  grind

end UniversalAlgebra

section RationalBounds

def rho2 (k : Rat) : Rat :=
  ((15 + k^2) * k) / (60 + 6 * k^2)

def sig2 : Rat := 17 / 50

def gammaW (b gwg : Rat) : Rat :=
  3 - (12 + 2 / gwg) * b * rho2 (6 * b) - 14 * b^2 * sig2^2

def gammaH (b gwg : Rat) : Rat :=
  3 - (6 + 6 * gwg) * b * rho2 (6 * b) - 12 * b^2 * sig2^2

theorem gbn_unif_17_50 :
    (1731/2500 : Rat) < gammaW (17/50) (9/7) ∧
    (1731/2500 : Rat) < gammaH (17/50) (9/7) ∧
    (17/50 : Rat) / (1731/2500) = 850/1731 ∧
    (850/1731 : Rat) < 1/2 ∧
    (1/11 : Rat) < 17/50 := by
  decide +kernel

theorem gbn_napkin_1_3 :
    (36/50 : Rat) < gammaW (1/3) (5/4) ∧
    (36/50 : Rat) < gammaH (1/3) (5/4) ∧
    (1/3 : Rat) / (36/50) < 1/2 := by
  decide +kernel

theorem gap_rho_19_50 :
    (3/20 : Rat) < gammaW (19/50) (13/10) ∧
    (3/20 : Rat) < gammaH (19/50) (13/10) := by
  decide +kernel

theorem score2_casimir_weights :
    (3/4 : Rat) / 6 + (1/4 : Rat) / 14 = 1/7 ∧
    -(1/48 : Rat) + 2/84 = 1/336 := by
  decide +kernel

theorem score2_witness_51_50 :
    3 * (8/21 : Rat)^2 / 2 = 32/147 ∧
    (32/147 : Rat) * (51/50)^6 < 1/4 ∧
    (1/4 : Rat) < (3/2 : Rat)^2 := by
  decide +kernel

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

def besselLo (x : Rat) (n kMax : Nat) : Rat :=
  (List.range (kMax + 1)).foldl (fun acc k =>
    acc + x^k * mkRat 1 (fact k * fact (n + k))) 0

def besselNextRatio (x : Rat) (n kMax : Nat) : Rat :=
  x * mkRat 1 ((kMax + 1) * (n + kMax + 1))

def besselHi (x : Rat) (n kMax : Nat) : Rat :=
  let lastTerm := x^kMax * mkRat 1 (fact kMax * fact (n + kMax))
  let r := besselNextRatio x n kMax
  besselLo x n kMax + lastTerm * r / (1 - r)

def lowerLayerCap32 (t : Rat) : Rat :=
  let line := (1 + t) / (1 - t)
  let directed := line / (1 - t * line)
  let missing := 4 * directed - 2 * line - 4 / (1 - 2 * t) + 4 / (1 - t) - 1
  let tail := 4 * t * (3 * t)^32 / (1 - 3 * t)
  t * (missing + 8 * t^5 - tail)

theorem shearer_obstruction_1011_1000 :
    let bc : Rat := 1011 / 1000
    let x := bc^2 / 4
    besselNextRatio x 1 4 < (1/2 : Rat) ∧
    besselNextRatio x 2 4 < (1/2 : Rat) ∧
    (8/33 : Rat) < (bc / 2) * besselLo x 2 4 / besselHi x 1 4 ∧
    (1001/1000 : Rat) < lowerLayerCap32 (8/33) := by
  decide +kernel

theorem saddle_obstruction_51_50 :
    let b : Rat := 51 / 50
    let x := 26 * b^2 / 4
    besselNextRatio x 1 9 < (1/2 : Rat) ∧
    besselNextRatio x 2 9 < (1/2 : Rat) ∧
    3 - 15 * b^2 * besselLo x 2 9 / besselHi x 1 9 < (-11/10 : Rat) := by
  decide +kernel

theorem saddle_obstruction_4_5 :
    let b : Rat := 4 / 5
    let x := 26 * b^2 / 4
    besselNextRatio x 1 7 < (1/2 : Rat) ∧
    besselNextRatio x 2 7 < (1/2 : Rat) ∧
    3 - 15 * b^2 * besselLo x 2 7 / besselHi x 1 7 < (-1/20 : Rat) := by
  decide +kernel

end RationalBounds

#print axioms stein_par_div
#print axioms stein_perp_div
#print axioms stein_piece1_sos
#print axioms stein_num2_expand
#print axioms stein_norm_poly
#print axioms cubic_s_sos
#print axioms quartic_s_sos
#print axioms linear_quad_split
#print axioms stein_case1_sos
#print axioms stein_case2_shift
#print axioms stein_rem_norm_sos
#print axioms single_edge_quad
#print axioms single_edge_casimir_16
#print axioms two_edge_decomp
#print axioms two_edge_spin0_invariance
#print axioms two_edge_casimir_8
#print axioms gbn_unif_17_50
#print axioms gbn_napkin_1_3
#print axioms gap_rho_19_50
#print axioms score2_casimir_weights
#print axioms score2_witness_51_50
#print axioms shearer_obstruction_1011_1000
#print axioms saddle_obstruction_51_50
#print axioms saddle_obstruction_4_5

end GBNCarbon
