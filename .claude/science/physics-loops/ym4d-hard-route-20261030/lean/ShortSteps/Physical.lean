import Calibration
import Local

namespace GapChain.ShortSteps
open Filter
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section

theorem size_shift (i r : ℕ) : size (i+r) ≤ 2^r * size i := by
  induction r with
  | zero => simp
  | succ r ih =>
    rw [pow_succ', mul_assoc, ← Nat.add_assoc]
    have h := (sizes (i+r)).2.2
    omega

/-- Uniform over every admissible starting scale and every coupling
in the last B units. If a low value is present there, the absence of
a specific scalar gap forces a large positive action response on
a comparable box before reaching the calibrated endpoint. -/
theorem physical {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}
    (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {A r : ℕ} (hA : 0 < A)
    {B D : ℝ} (hD : 0 ≤ D) (hr : D*B < (r:ℝ)*(3/1235))
    (hbad : ¬ Gapped S (262144*(2^r*A))) :
    ∀ᶠ j in atTop,
      let β := betaAt L M (K j) g₀
      ∀ i, size i ≤ A*L^(K j : ℕ) → ∀ a, 0 < a → a ≤ β → β-a ≤ B →
        pressure (size i) a ≤ high →
          ∃ k, i < k ∧ k ≤ i+r ∧ ∃ x, a < x ∧ x < β ∧
            low < pressure (size k) x ∧ pressure (size k) x < high ∧
            D < excess (size k) x := by
  filter_upwards [escape hL h (by positivity : 0 < 2^r*A) hbad] with j hj
  refine fun i hi a ha hb hdist hp => ?_
  have hsize : size (i+r) ≤ 2^r*A*L^(K j : ℕ) := by
    rw [mul_assoc]
    exact (size_shift i r).trans (Nat.mul_le_mul_left _ hi)
  exact large_response ha hb hD hp (hj _ hsize).2
    ((mul_le_mul_of_nonneg_left hdist hD).trans_lt hr)

/-- A cold box may be found at a lower coupling. Only one-sided
control on the indicated band of the r larger boxes is used. -/
def shifted (A r : ℕ) (B D : ℝ) (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) : Prop :=
  ∃ᶠ j in atTop,
    let β := betaAt L M (K j) g₀
    ∃ i, size i ≤ A*L^(K j : ℕ) ∧ ∃ a, 0 < a ∧ a ≤ β ∧ β-a ≤ B ∧
      pressure (size i) a ≤ high ∧ ∀ k, i < k → k ≤ i+r → ∀ x, a < x → x < β →
        low < pressure (size k) x → pressure (size k) x < high → excess (size k) x ≤ D

theorem shifted_gap {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}
    (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {A r : ℕ} (hA : 0 < A)
    {B D : ℝ} (hD : 0 ≤ D) (hr : D*B < (r:ℝ)*(3/1235))
    (hs : shifted A r B D L M g₀ K) : Gapped S (262144*(2^r*A)) := by
  by_contra hbad
  unfold shifted at hs
  obtain ⟨j,⟨i,hi,a,ha,hb,hd,hp,hc⟩,hj⟩ :=
    (hs.and_eventually (physical hL h hA hD hr hbad)).exists
  obtain ⟨k,hl,hu,x,hx,hx',hlo,hhi,he⟩ := hj i hi a ha hb hd hp
  exact he.not_ge (hc k hl hu x hx hx' hlo hhi)

#print axioms shifted_gap
#print axioms size_shift
#print axioms physical
end
end GapChain.ShortSteps
