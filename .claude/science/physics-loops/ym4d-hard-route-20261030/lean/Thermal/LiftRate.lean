import Thermal.LiftBlockCov
import Thermal.LiftPhysical

/-! Reserve half the exponent for physical separation. This allows
an arbitrary fixed exponential weight as well as powers of the cutoff. -/

namespace GapChain.Thermal
open Wilson Wilson.Assembly Filter ShortSteps
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section
variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem sign_rate (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) {m : ℝ} (hm : 0 < m)
    (r : ℕ) :
    ∀ᶠ j in atTop, 64 ≤ betaAt L M (K j) g₀ ∧
      ∀ k : ℕ, 24*(r+1) ≤ k → ∀ t : ℝ, t ≤ mesh L K j * k →
        8 * Real.exp (-(betaAt L M (K j) g₀ * k / 4)) ≤ mesh L K j ^ r * Real.exp (-m*t) := by
  have hl : 0 < L := by have := hL.2; omega
  filter_upwards [sign_scales (T := 1) hL hw (by norm_num : (0:ℝ) < 1),
    beta_fits hL hw hm (by norm_num : (0:ℝ) < 1)] with j h ht
  let β := betaAt L M (K j) g₀
  let A := (K j:ℝ)*Real.log L
  have hA : 10000 ≤ A := h.1
  have hb : 37/100*A ≤ β := h.2.1
  have hp : 64 ≤ β := by linarith only [hA,hb]
  refine ⟨hp,fun k hk t hd => ?_⟩
  have ha := mesh_pos hl K j
  have h₀ : mesh L K j * m ≤ 1 := (le_mul_of_one_le_right
    (mul_pos ha hm).le (show 1 ≤ β by linarith only [hp])).trans (by rwa [mul_assoc])
  have h₁ : m*t ≤ β*k/8 := by
    linarith only [mul_le_mul_of_nonneg_left hd hm.le,
      mul_le_mul_of_nonneg_right (h₀.trans (show 1 ≤ β/8 by linarith only [hp]))
        (Nat.cast_nonneg (α := ℝ) k)]
  have hr : 24*((r:ℝ)+1) ≤ k := by exact_mod_cast hk
  rw [mesh_exp hl]
  have he : 8 ≤ Real.exp A := by linarith only [hA,Real.add_one_le_exp A]
  refine (mul_le_mul_of_nonneg_right he (Real.exp_pos _).le).trans ?_
  rw [← Real.exp_add,← Real.exp_add,Real.exp_le_exp]
  change A + -(β * k / 4) ≤ -((r:ℝ)*A) + -m*t
  have h₂ : A ≤ 3*β := by linarith only [hb,hA]
  linarith only [h₁,mul_le_mul_of_nonneg_left hr (by linarith only [hp] : 0 ≤ β),
    mul_le_mul_of_nonneg_left h₂ (by positivity : 0 ≤ (r:ℝ)+1)]

theorem block_rate (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) {m : ℝ} (hm : 0 < m)
    (d r : ℕ) :
    ∀ᶠ j in atTop, ∀ N : Sides, (∀ i l : Dir, i ≠ l → canReflect N i ∨ canReflect N l) →
      ∀ k : ℕ, 24*(d+r+1) ≤ k → (∀ l, k ≤ N l) →
      ∀ A B : Plaquettes N, (∀ p ∈ A, ∀ q ∈ B, ¬faceBox k p q) →
      ∀ f g : C(Config N,ℝ), seesBlock A f → (∀ X, |f X| ≤ 1) →
        seesBlock B g → (∀ X, |g X| ≤ 1) →
      ∀ t c : ℝ, t ≤ mesh L K j * k →
        |c| * (2 * (A.card:ℝ) + B.card) * mesh L K j ^ d ≤ 1 →
        let β := betaAt L M (K j) g₀
        |c * wilsonCov β f g - c * wilsonCov β (localBlock β k A f) (localBlock β k B g)| ≤
          mesh L K j ^ r * Real.exp (-m*t) := by
  have hl : 0 < L := by have := hL.2; omega
  filter_upwards [sign_rate hL hw hm (d+r)] with j h
  intro N hN k hk hn A B hs f g hf hf' hg hg' t c ht hc
  have ha := mesh_pos hl K j
  dsimp only
  rw [← mul_sub,abs_mul]
  refine (mul_le_mul_of_nonneg_left ((local_block_cov h.1 (by omega : 0 < k) hn hN
    hf hf' hg hg' hs).trans (mul_le_mul_of_nonneg_left (h.2 k hk t ht)
      (by positivity))) (abs_nonneg c)).trans ?_
  rw [pow_add]
  have he := mul_le_mul_of_nonneg_right hc
    (show 0 ≤ mesh L K j ^ r * Real.exp (-m*t) by positivity)
  simpa only [one_mul,mul_assoc] using he

#print axioms sign_rate
#print axioms block_rate
end
end GapChain.Thermal
