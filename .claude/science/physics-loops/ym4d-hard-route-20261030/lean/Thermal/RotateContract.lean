import Thermal.RotateStep

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
open Filter Stage3b ShortSteps Wilson.Assembly
open scoped BigOperators Topology InnerProductSpace ComplexConjugate
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction LimitTheorem
open InfiniteLattice
variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

def RotateContract (d : ℕ) (β : ℝ) (V : ℕ) (a t : ℝ) :=
  ∀ (b : ZMod V) (k : ℕ) (G : C(ChannelSpace V,ℝ)), channelShellSpace β b k 0 G →
    ∀ n : ℕ, (1+(n:ℝ))^(4*d) * a ≤ 1 →
    (∀ g, (∫ z, g z ∂channelLaw β V) = 0 → RotateProbe n d β g G) →
    let U := channelMean (channelInside (channelRadius b) (k+1)) β G
    let B := channelForm (channelLaw β V)
    B U U ≤ Real.exp (-t)^2 * B G G

theorem rotate_exponential {A u v t : ℝ} (ht : 0 < t) (ha : 0 ≤ A) (hv : 0 ≤ v)
    (hs : u ≤ A * (v-u)) (hb : (Real.exp (2*t)-1)*A ≤ 1) :
    u ≤ Real.exp (-t)^2 * v := by
  rcases le_total u v with h|h
  · apply le_of_mul_le_mul_left _ (Real.exp_pos (2*t))
    rw [← mul_assoc,sq,← Real.exp_add,← Real.exp_add,
      show 2*t + (-t + -t) = 0 by ring,Real.exp_zero,one_mul]
    have hh : 0 ≤ Real.exp (2*t) - 1 := sub_nonneg.mpr (Real.one_le_exp_iff.mpr (by positivity))
    linarith only [mul_le_mul_of_nonneg_left hs hh,
      mul_le_mul_of_nonneg_right hb (sub_nonneg.mpr h)]
  have h₀ := hs.trans (mul_nonpos_of_nonneg_of_nonpos ha (sub_nonpos.mpr h))
  exact h₀.trans (mul_nonneg (sq_nonneg _) hv)

theorem rotate_contract (hL : Conventions.IsAdmissibleBlockingFactor L) {X₂ X₄}
    (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) {m : ℝ} (hm : 0 < m) (d : ℕ) :
    ∀ᶠ j in atTop, ∀ V, 2 ≤ V →
      RotateContract d (betaAt L M (K j) g₀) V (mesh L K j) (m*mesh L K j) := by
  have hl : 1 < L := by have := hL.2; omega
  have hk : StrictMono fun j => (K j : ℕ) := fun _ _ h => hw.inputs.strictMono h
  let E := Real.exp 4 + Real.exp 1
  have he : 0 < E := by unfold E; positivity
  have hr : 0 < 2*E*m := by positivity
  filter_upwards [rotate_rate hL hw hr d,rotate_decay hl hk 0 (4*m)] with j hj hsmall
  obtain ⟨p,hp,hc⟩ := hj
  rw [pow_zero,mul_one] at hsmall
  let a := mesh L K j
  have ha : 0 < a := mesh_pos (by omega) K j
  have ht := mul_pos hm ha
  have hx := rotate_exp ht.le (by unfold a; linarith only [hsmall])
  have hy : (Real.exp (2*(m*a))-1)*E ≤ Real.exp (2*(2*E*m*a))-1 := by
    linarith only [mul_le_mul_of_nonneg_right hx he.le,Real.add_one_le_exp (2*(2*E*m*a))]
  intro V hV b k G hg n hn hT
  let B := (rotatePrice n p ^ d)^2
  have hB : 0 ≤ B := sq_nonneg _
  apply rotate_exponential ht (by positivity) (channel_pos ..)
    (rotate_step hV (hw.inputs.beta_pos j).le hg hp hT)
  have h := hc n hn
  change 32 * (Real.exp (2*(2*E*m*a))-1) * (B * Real.exp 1) ≤ 1 at h
  change (Real.exp (2*(m*a))-1) * (18 * B * E) ≤ 1
  have hz : 0 ≤ Real.exp (2*(2*E*m*a))-1 :=
    sub_nonneg.mpr (Real.one_le_exp_iff.mpr (by positivity))
  have h₁ := mul_nonneg hz hB
  linarith only [h,h₁,mul_le_mul_of_nonneg_right hy hB,
    mul_le_mul_of_nonneg_left (Real.one_le_exp_iff.mpr (by norm_num : (0:ℝ) ≤ 1)) h₁]

#print axioms rotate_exponential
#print axioms rotate_contract
end
end GapChain.Thermal
