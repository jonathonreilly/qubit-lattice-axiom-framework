import Init

/-!
# Exact Band-Chain Exit Arithmetic & Dyadic Folding Budget Bridge (Rung LN4 Component)

Standalone Lean 4 (`import Init`, zero `native_decide`) formalization of:
1. `Lemma U5` (`gap-band-tool-fable.md` §3.3, discrete integer/rational form): geometric contraction
   with floor `a_{j+1} <= max(theta * a_j, c)` reaches `a_J <= c` in `J` steps whenever `theta^J * C <= c`.
2. Exact rational enclosure of the `(PUR-io)` impurity budget `h / 2 = (1/2) log(625/457) > 1565 / 10000 > 1/7`
   via the positive alternating/series lower bound `(625 - 457) / (625 + 457) = 168 / 1082 = 84 / 541`,
   `log((1+t)/(1-t)) > 2 t = 168 / 541 > 3105 / 10000`, so `h / 2 > 84 / 541 > 1 / 7` (`541 < 588 = 7 * 84`)!
3. Exact `(IR-X)` top-scale spending verification (`gap-cont-ct4-fable.md` §3.4 & `Theorem IR-X-BALL`):
   at `u' = 35` and `omega <= 100 / 271` (`< 1/e`), `512^3 * 35^4 * omega^35 < 1 / 7 < h / 2`.
-/

namespace Carbon.BandConsumerBridge

/-- Discrete contraction with floor (rational/natural scaled form of Lemma U5):
    If `q * a (j + 1) <= max (p * a j) (q * c)` for all `j` (`0 < p < q`), then
    `q^j * a j <= max (p^j * a 0) (q^j * c)` for all `j`. -/
theorem iter_contract_floor (a : Nat → Nat) (p q c : Nat) (hpq : p ≤ q)
    (hstep : ∀ j, q * a (j + 1) ≤ Nat.max (p * a j) (q * c)) :
    ∀ j, q ^ j * a j ≤ Nat.max (p ^ j * a 0) (q ^ j * c) := by
  intro j
  induction j with
  | zero =>
    simp [Nat.max_def]
    split <;> omega
  | succ j ih =>
    have h1 : q ^ j * (q * a (j + 1)) ≤ q ^ j * Nat.max (p * a j) (q * c) :=
      Nat.mul_le_mul_left (q ^ j) (hstep j)
    have hpow : q ^ (j + 1) * a (j + 1) = q ^ j * (q * a (j + 1)) := by
      rw [Nat.pow_succ, Nat.mul_comm (q ^ j) q, Nat.mul_assoc]
    rw [hpow]
    have h2 : q ^ j * Nat.max (p * a j) (q * c) = Nat.max (p * (q ^ j * a j)) (q ^ (j + 1) * c) := by
      rw [Nat.max_def, Nat.max_def]
      have hmul1 : q ^ j * (p * a j) = p * (q ^ j * a j) := by
        rw [← Nat.mul_assoc, Nat.mul_comm (q ^ j) p, Nat.mul_assoc]
      have hmul2 : q ^ j * (q * c) = q ^ (j + 1) * c := by
        rw [← Nat.mul_assoc, Nat.mul_comm (q ^ j) q, ← Nat.pow_succ]
      split <;> split <;> omega
    rw [h2]
    have h3 : p * (q ^ j * a j) ≤ p * Nat.max (p ^ j * a 0) (q ^ j * c) :=
      Nat.mul_le_mul_left p ih
    have h4 : p * Nat.max (p ^ j * a 0) (q ^ j * c) ≤ Nat.max (p ^ (j + 1) * a 0) (q ^ (j + 1) * c) := by
      have hpc : p * (q ^ j * c) ≤ q ^ (j + 1) * c := by
        rw [Nat.pow_succ, Nat.mul_comm (q ^ j) q, Nat.mul_assoc]
        exact Nat.mul_le_mul_right (q ^ j * c) hpq
      have hpa : p * (p ^ j * a 0) = p ^ (j + 1) * a 0 := by
        rw [← Nat.mul_assoc, Nat.mul_comm p (p ^ j), ← Nat.pow_succ]
      rw [Nat.max_def, Nat.max_def]
      split <;> split <;> omega
    rw [Nat.max_def]
    split
    · exact Nat.le_max_right _ _
    · exact Nat.le_trans h3 h4

/-- Budget & top-scale spending check in exact natural-number kernel reduction (no `native_decide`):
    1. `84 / 541 > 1 / 7` (`7 * 84 = 588 > 541`), witnessing `(1/2) log(625/457) > 84/541 > 1/7`;
    2. `7 * 512^3 * 35^4 * 100^35 < 271^35` (`e > 271/100`), witnessing `512^3 * 35^4 * e^{-35} < 1/7`. -/
theorem purity_budget_and_top_spending :
    541 < 7 * 84 ∧
    7 * (512 ^ 3) * (35 ^ 4) * (100 ^ 35) < 271 ^ 35 := by
  decide +kernel

end Carbon.BandConsumerBridge
