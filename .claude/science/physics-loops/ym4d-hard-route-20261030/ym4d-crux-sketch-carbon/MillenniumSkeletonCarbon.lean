import Init

/-!
# Formalized Algebraic, Rational, and Discrete Stopping Lemmas for `library/gap-crux-sketch-carbon.md`

Queue item: Q5 (Carbon independent Millennium skeleton draft).
Intended replay environment: Lean 4.36.0 (`import Init` only; no `Mathlib`, no `sorry`,
no `axiom`, and never `native_decide`).
Note: Not called Lean-checked until replayed on Lean 4.36.0 by the lead.
-/

namespace MillenniumSkeletonCarbon
set_option Elab.async false
set_option maxHeartbeats 0
set_option maxRecDepth 100000

/-- Sum of `(2 * d - 1)` over a list of primitive Chevalley Casimir degrees. -/
def hopfChevalleyDim : List Nat → Nat
  | [] => 0
  | d :: ds => (2 * d - 1) + hopfChevalleyDim ds

/-- Product of primitive Chevalley Casimir degrees (order of the Weyl group). -/
def weylOrder : List Nat → Nat
  | [] => 1
  | d :: ds => d * weylOrder ds

/-- Lemma 2.1: Exceptional compact simple Lie algebra Hopf-Chevalley & Weyl-order checks. -/
theorem exceptional_cartan_checks :
    hopfChevalleyDim [2, 6] = 14 ∧
    weylOrder [2, 6] = 12 ∧
    hopfChevalleyDim [2, 6, 8, 12] = 52 ∧
    weylOrder [2, 6, 8, 12] = 1152 ∧
    hopfChevalleyDim [2, 5, 6, 8, 9, 12] = 78 ∧
    weylOrder [2, 5, 6, 8, 9, 12] = 51840 ∧
    hopfChevalleyDim [2, 6, 8, 10, 12, 14, 18] = 133 ∧
    weylOrder [2, 6, 8, 10, 12, 14, 18] = 2903040 ∧
    hopfChevalleyDim [2, 8, 12, 14, 18, 20, 24, 30] = 248 ∧
    weylOrder [2, 8, 12, 14, 18, 20, 24, 30] = 696729600 := by
  decide +kernel

/-- Classical Hopf-Chevalley parametric identity for `B_n` and `C_n`:
    `sum_{k=0}^{n-1} (4k + 3) = n * (2n + 1)`. -/
def bcSum : Nat → Int
  | 0 => 0
  | n + 1 => bcSum n + (4 * Int.ofNat n + 3)

theorem bc_hopf_chevalley (n : Nat) :
    bcSum n = Int.ofNat n * (2 * Int.ofNat n + 1) := by
  induction n with
  | zero => rfl
  | succ k ih =>
    simp only [bcSum, ih]
    grind

/-- Proposition 5.1(3) & Theorem 2.4 rational checks (`decide +kernel` over `Rat`):
    1. `SU(2)` (`dim = 3, h_dual = 2`) in `11 * dim * h_dual / 48` equals `11 / 8` (row 2032);
    2. 6-term harmonic-dyadic lower bound on `log 2` equals `1327 / 1920 > 2 / 3`;
    3. Base `q = 2` factor `3 * 15 * (1327 / 1920) = 3981 / 128 > 1 / 81`;
    4. `LEAF-5` MET quadratic roots at `a_far = 3/8, a_near = 1/2`. -/
theorem exact_rational_certificates :
    (11 * 3 * 2 / 48 : Rat) = 11 / 8 ∧
    ((1/2 : Rat) + 1/8 + 1/24 + 1/64 + 1/160 + 1/384 = 1327 / 1920) ∧
    ((2/3 : Rat) < 1327 / 1920) ∧
    ((1/81 : Rat) < 3 * 15 * (1327 / 1920)) ∧
    ((1/2 : Rat) * (1/2)^2 - (1/2) + (3/8) = 0) ∧
    ((1/2 : Rat) * (3/2)^2 - (3/2) + (3/8) = 0) := by
  decide +kernel

/-- Theorem 2.4 (`G-TORUS-WARN`), Part 1: Universal polynomial identity over any commutative ring
    `q^4 * (3 * N^4 - 3) - (3 * (q * N)^4 - 3) + 6 * (q^4 - 1) = 3 * (q^4 - 1)`. -/
theorem torus_cochain_exponent_cancellation {R : Type} [Lean.Grind.CommRing R] (q N : R) :
    q^4 * (3 * N^4 - 3) - (3 * (q * N)^4 - 3) + 6 * (q^4 - 1) = 3 * (q^4 - 1) := by
  grind

/-- Exact ring decomposition `(q^4 - 1) - 15*(q - 1) = (q-2)^4 + 8*(q-2)^3 + 24*(q-2)^2 + 17*(q-2)`. -/
theorem pow4_margin_identity {R : Type} [Lean.Grind.CommRing R] (q : R) :
    (q^4 - 1) - 15 * (q - 1) =
      (q - 2)^4 + 8 * (q - 2)^3 + 24 * (q - 2)^2 + 17 * (q - 2) := by
  grind

/-- Helper: For every integer `q >= 2`, `15 * (q - 1) <= q^4 - 1`. -/
theorem pow4_sub_one_ge_fifteen_mul (q : Int) (hq : 2 ≤ q) :
    15 * (q - 1) ≤ q^4 - 1 := by
  have hu : 0 ≤ q - 2 := by omega
  have hu2 : 0 ≤ (q - 2) * (q - 2) := Int.mul_nonneg hu hu
  have hu3 : 0 ≤ (q - 2) * ((q - 2) * (q - 2)) := Int.mul_nonneg hu hu2
  have hu4 : 0 ≤ (q - 2) * ((q - 2) * ((q - 2) * (q - 2))) := Int.mul_nonneg hu hu3
  have hid := pow4_margin_identity q
  have hpow2 : (q - 2)^2 = (q - 2) * (q - 2) := by grind
  have hpow3 : (q - 2)^3 = (q - 2) * ((q - 2) * (q - 2)) := by grind
  have hpow4 : (q - 2)^4 = (q - 2) * ((q - 2) * ((q - 2) * (q - 2))) := by grind
  omega

/-- Theorem 2.4 (`G-TORUS-WARN`), Part 2: Using `log 2 > 1327 / 1920`, for EVERY integer `q >= 2`
    we have `3 * (q^4 - 1) * (1327 / 1920) > (q - 1) / 81`, cleared of denominators as
    `1920 * (q - 1) < 81 * 3 * 1327 * (q^4 - 1)`. -/
theorem cubSeed_violated_on_quotient_group (q : Int) (hq : 2 ≤ q) :
    1920 * (q - 1) < 81 * 3 * 1327 * (q^4 - 1) := by
  have h15 := pow4_sub_one_ge_fifteen_mul q hq
  omega

/-- Inductive helper for Proposition 5.1(1) (`STOP-LEMMA`): if `Sigma m >= Xcross` for all `m < k`,
    then `Sigma k <= Sigma 0 - k * delta`. -/
theorem descent_iterated (Sigma : Nat → Int) (Xcross delta : Int)
    (hstep : ∀ m : Nat, Xcross ≤ Sigma m → Sigma (m + 1) ≤ Sigma m - delta) :
    ∀ k : Nat, (∀ m : Nat, m < k → Xcross ≤ Sigma m) →
      Sigma k ≤ Sigma 0 - (Int.ofNat k) * delta
  | 0, _ => by grind
  | k + 1, hall => by
    have ih := descent_iterated Sigma Xcross delta hstep k (fun m hm => hall m (by omega))
    have hk : Xcross ≤ Sigma k := hall k (by omega)
    have hnext := hstep k hk
    have hcast : Int.ofNat (k + 1) * delta = Int.ofNat k * delta + delta := by grind
    omega

/-- Proposition 5.1(1) (`STOP-LEMMA`): Conditional downward drift `Sigma(m+1) <= Sigma(m) - delta`
    above `Xcross` (`delta > 0`) forces `Sigma m < Xcross` within at most `M1` steps whenever
    `X0 - Xcross < M1 * delta`. -/
theorem conditional_stiffness_stops (Sigma : Nat → Int) (X0 Xcross delta : Int) (M1 : Nat)
    (hinit : Sigma 0 ≤ X0)
    (hstep : ∀ m : Nat, Xcross ≤ Sigma m → Sigma (m + 1) ≤ Sigma m - delta)
    (hbound : X0 - Xcross < (Int.ofNat M1) * delta) :
    ∃ m : Nat, m ≤ M1 ∧ Sigma m < Xcross := by
  suffices ¬ (∀ m : Nat, m ≤ M1 → Xcross ≤ Sigma m) by
    exact Classical.byContradiction fun hno =>
      this fun m hm => Classical.byContradiction fun hlt =>
        hno ⟨m, hm, Int.lt_of_not_ge hlt⟩
  intro hall
  have hM1 := descent_iterated Sigma Xcross delta hstep M1 (fun m hm => hall m (by omega))
  have hlast : Xcross ≤ Sigma M1 := hall M1 (Nat.le_refl M1)
  omega

#print axioms exceptional_cartan_checks
#print axioms bc_hopf_chevalley
#print axioms exact_rational_certificates
#print axioms torus_cochain_exponent_cancellation
#print axioms pow4_margin_identity
#print axioms pow4_sub_one_ge_fifteen_mul
#print axioms cubSeed_violated_on_quotient_group
#print axioms conditional_stiffness_stops

end MillenniumSkeletonCarbon
