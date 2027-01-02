import Thermal.RotateScale

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
open Filter ShortSteps Wilson.Assembly SeparatedTuples LimitTheorem
open scoped Topology

theorem rotate_budget {n d p : ℕ} {a k C m : ℝ}
    (ha : 0 < a) (hc : 0 ≤ C) (hk : 0 ≤ k) (hm : 0 < m) (ht : 4*(m*a) ≤ 1)
    (hb : a*k^(8*d)*((128*m*Real.exp 1)^2 * C^(4*d)) ≤ 1)
    (hn : (1+(n:ℝ))^(4*d) * a ≤ 1)
    (hp : rotatePrice n p ≤ (1+n)*C*k^2) :
    32 * (Real.exp (2*(m*a))-1) * rotateCost n d p ≤ 1 := by
  let B := rotatePrice n p
  have hz : 0 < B := zero_lt_one.trans_le (rotate_price ..)
  have hh : (128*m*Real.exp 1 * a * (B^d)^2)^2 ≤ 1 := by
    calc
      _ = (128*m*Real.exp 1)^2 * a^2 * B^(4*d) := by
        rw [Nat.mul_comm 4,pow_mul]
        ring
      _ ≤ (128*m*Real.exp 1)^2 * a^2 * ((1+n)*C*k^2)^(4*d) := by gcongr
      _ = ((1+(n:ℝ))^(4*d) * a) * (a*k^(8*d)*((128*m*Real.exp 1)^2 * C^(4*d))) := by
        rw [mul_pow ((1+(n:ℝ))*C),mul_pow (1+(n:ℝ)),← pow_mul k,← Nat.mul_assoc 2 4]
        ring
      _ ≤ 1 := mul_le_one₀ hn (by positivity) hb
  have he : 128*m*Real.exp 1 * a * (B^d)^2 ≤ 1 := by
    nlinarith only [hh,sq_nonneg (128*m*Real.exp 1 * a * (B^d)^2-1)]
  have hw := rotate_exp (mul_pos hm ha).le ht
  change _ * ((B^d)^2 * Real.exp 1) ≤ _
  linarith only [he,mul_le_mul_of_nonneg_right hw
    (show 0 ≤ (B^d)^2 * Real.exp 1 by positivity)]

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

/-- A single dyadic angle works at all volumes and for all supports in range. -/
theorem rotate_rate (hL : Conventions.IsAdmissibleBlockingFactor L) {X₂ X₄}
    (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) {m : ℝ} (hm : 0 < m) (d : ℕ) :
    ∀ᶠ j in atTop, ∃ p : ℕ, 24*betaAt L M (K j) g₀*d ≤ 2^p ∧
      ∀ n : ℕ, (1+(n:ℝ))^(4*d) * mesh L K j ≤ 1 →
      32 * (Real.exp (2*(m*mesh L K j))-1) * rotateCost n d p ≤ 1 := by
  have hl : 1 < L := by have := hL.2; omega
  have hk : StrictMono fun j => (K j : ℕ) := fun _ _ h => hw.inputs.strictMono h
  have hlog : 0 < Real.log L := Real.log_pos (by exact_mod_cast hl)
  let A : ℝ := 0.38 * Real.log L
  have ha : 0 ≤ A := by unfold A; positivity
  have hc : 0 ≤ rotateConst A d := by unfold rotateConst; positivity
  filter_upwards [hw.2.2.2.2.2.1.eventually (gt_mem_nhds calibration_bound),
    rotate_decay hl hk 0 (4*m),
    rotate_decay hl hk (8*d) ((128*m*Real.exp 1)^2 * (rotateConst A d)^(4*d))]
    with j hj ht hb
  have hp : 1 ≤ (K j:ℝ) := by exact_mod_cast (K j).property
  change betaAt L M (K j) g₀ / ((K j:ℝ)*Real.log L) < 0.38 at hj
  have hu : betaAt L M (K j) g₀ ≤ A * (K j:ℝ) := by
    unfold A
    linarith only [(div_lt_iff₀ (mul_pos (zero_lt_one.trans_le hp) hlog)).mp hj]
  obtain ⟨p,he,hw'⟩ := rotate_power ha hp (hw.inputs.beta_pos j).le hu d
  rw [pow_zero,mul_one] at ht
  exact ⟨p,he,fun n hn => rotate_budget (mesh_pos (by omega) K j)
    hc (zero_le_one.trans hp) hm (by linarith only [ht]) hb hn (hw' n)⟩

#print axioms rotate_budget
#print axioms rotate_rate
end
end GapChain.Thermal
