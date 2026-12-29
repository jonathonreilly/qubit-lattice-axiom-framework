import WilsonPair

/-!
The coefficient of one step is the two-layer response squared,
averaged under the squared inner prediction. All quantities here
are computed on the same finite Wilson lattice.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Fold
variable {N : ℕ} {G : GaugeModel} (d : Depth N)
  [NeZero N] (β : ℝ)

def ratio (G : GaugeModel) (r R : ℕ) := paidAt d β G r R / powerAt d β G r

theorem power_nn (G : GaugeModel) (r : ℕ) : 0 ≤ powerAt d β G r :=
  integral_nonneg fun _ => sq_nonneg _

theorem paid_nn (G : GaugeModel) (r R : ℕ) : 0 ≤ paidAt d β G r R :=
  integral_nonneg fun _ => sq_nonneg _

theorem ratio_nn (G : GaugeModel) (r R : ℕ) : 0 ≤ ratio d β G r R :=
  div_nonneg (paid_nn _ _ _ _ _) (power_nn _ _ _ _)

variable [SecondCountableTopology G.Carrier] (ct : Continuous G.normalizedRealTrace)
  (symm : SymmTrace G)

include ct symm in
theorem paid_le (r R : ℕ) : paidAt d β G r R ≤ powerAt d β G r := by
  have : IsProbabilityMeasure (law G N β) := probability G ct β
  have cx := predict_cont d ct β r
  have cq : Continuous (response (G := G) d (screen r R) β r) :=
    (model d (screen r R) ct symm β).q_cont r
  unfold paidAt powerAt
  apply integral_mono
  · exact ((cx.mul cq).pow 2).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  · exact (cx.pow 2).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  intro U
  dsimp only
  rw [mul_pow]
  apply mul_le_of_le_one_right (sq_nonneg _)
  have h := response_lt d (screen r R) ct symm β r U
  nlinarith [sq_abs (response d (screen r R) β r U),abs_nonneg (response d (screen r R) β r U)]

include ct symm in
theorem ratio_le (r R : ℕ) : ratio d β G r R ≤ 1 :=
  div_le_one_of_le₀ (paid_le d β ct symm r R) (power_nn d β G r)

include ct symm in
theorem pay (r R : ℕ) : powerAt d β G r * ratio d β G r R = paidAt d β G r R := by
  unfold ratio
  rcases (power_nn d β G r).eq_or_lt with h|h
  · have z := le_antisymm ((paid_le d β ct symm r R).trans h.ge) (paid_nn d β G r R)
    rw [z,zero_div,mul_zero]
  · exact mul_div_cancel₀ _ h.ne'

variable (s : ℕ → ℕ)

def bound (G : GaugeModel) (k : ℕ) := powerAt d β G (s 0) *
  ∏ j ∈ range k, ratio d β G (s j) (s (j+1))

include ct symm in
theorem chain (start : 2 < s 0) (inc : StrictMono s) (k : ℕ) :
    powerAt d β G (s k) ≤ bound d β s G k := by
  induction k with
  | zero => simp [bound]
  | succ k ih =>
    have a := start.trans_le (inc.monotone (Nat.zero_le k))
    refine (step d ct symm β a (inc (Nat.lt_succ_self k))).trans ?_
    rw [← pay d β ct symm,bound,prod_range_succ,← mul_assoc]
    exact mul_le_mul_of_nonneg_right ih (ratio_nn _ _ _ _ _)

include ct symm in
theorem bound_pair (start : 2 < s 0) (inc : StrictMono s) (k : ℕ) {y : Site N}
    (far : s k + 2 ≤ d.r y)
    (split : ∀ x, d.r x = s k → s k ≤ d.r (-y+x)) :
    |pair G β y| ≤ bound d β s G k :=
  (pair_bound y ct β d (start.trans_le (inc.monotone (Nat.zero_le k))) far split).trans
    (chain d β ct symm s start inc k)

#print axioms ratio_le
#print axioms pay
#print axioms chain
#print axioms bound_pair
end ObliqueWilson.Fold
