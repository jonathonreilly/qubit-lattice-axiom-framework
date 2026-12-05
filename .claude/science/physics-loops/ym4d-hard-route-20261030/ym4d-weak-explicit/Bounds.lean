import Init

set_option autoImplicit false

namespace WeakExplicit

-- The physical inequalities are hand proofs. No declaration evaluates the coupling.
theorem singleFacePrice :
    8 * ((2 : Nat) ^ 2 - 1) = 24 ∧ 24 * 6 ^ 2 < (2 : Nat) ^ 10 := by
  decide
#print axioms singleFacePrice

theorem bumpCube :
    4 * (80 : Nat) ^ 2 < (3 * 64) ^ 2 ∧
    2 * (5 * 4) + 2 * 8 = 56 ∧ 56 + 2 * 4 = 64 := by
  decide
#print axioms bumpCube

theorem calibratedRootPrices :
    24 * (6 : Nat) ^ 2 = 9 * 96 ∧ 96 < (10 : Nat) ^ 2 ∧
    4 * (10 : Nat) ^ 2 = 20 ^ 2 ∧ 24 * 3 = 8 * 9 := by
  decide
#print axioms calibratedRootPrices

theorem namedCouplingPowers :
    (2 : Nat) ^ 40 + 1 < 2 ^ 41 ∧
    10 + 8 * 41 = 338 ∧ 2 * (2 : Nat) ^ 41 = 2 ^ 42 ∧
    338 + 5262 = 2 * 2800 ∧
    800 ≤ 2048 ∧ 2048 * (2 : Nat) ^ 30 = 2 ^ 41 := by
  decide
#print axioms namedCouplingPowers

theorem stoppingPowers :
    8 * (21 + 1) + 8 = 2 * 92 ∧
    8 * (23 + 1) = 2 * 92 + 8 ∧ 4 * 22 + 4 = 92 := by
  decide
#print axioms stoppingPowers

theorem floorPowers :
    4 * 200 = 800 ∧ 200 * 2 ^ 12 < (2 : Nat) ^ 20 ∧
    2 * 8 + 2 ≤ 20 ∧ 6 * (2 * 12 + 2) ≤ 200 ∧
    401 * 2 ^ 12 ≤ (2 : Nat) ^ 40 ∧
    203 * 2 ^ 19 ≤ (2 : Nat) ^ 60 := by
  decide
#print axioms floorPowers

theorem tailRates :
    15 * (4096 / 512 : Nat) - 1 = 119 ∧
    (4096 / 256 : Nat) - 1 = 15 ∧
    128 * 4096 = (2 : Nat) ^ 19 := by
  decide
#print axioms tailRates

theorem localityPowers :
    2 * 10 + 2 = 22 ∧ 2 * 41 = 60 + 22 ∧
    6 * 800 = 4800 ∧ 4800 < (2 : Nat) ^ 13 ∧ 13 + 28 = 41 := by
  decide
#print axioms localityPowers

-- Only an adjacent crossing is needed for the estimate at the stopping scale.
theorem adjacentCrossing (p : Nat → Prop) (test : DecidablePred p)
    (hzero : ¬ p 0) (n : Nat) :
    p n → ∃ i : Nat, i.succ ≤ n ∧ ¬ p i ∧ p i.succ := by
  induction n with
  | zero =>
    intro h
    exact False.elim (hzero h)
  | succ n ih =>
    intro hlast
    cases test n with
    | isFalse hprev =>
      exact ⟨n, Nat.le_refl _, hprev, hlast⟩
    | isTrue hprev =>
      cases ih hprev with
      | intro i h =>
        exact ⟨i, Nat.le_trans h.1 (Nat.le_succ n), h.2⟩
#print axioms adjacentCrossing

end WeakExplicit
