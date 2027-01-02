import Thermal.RotatePredict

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

theorem rotate_margin (hL : Conventions.IsAdmissibleBlockingFactor L) {X₂ X₄}
    (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) {m R : ℝ} (hm : 0 < m)
    (d : ℕ) (hr : 0 < R) :
    ∀ᶠ j in atTop, ∀ V, 2 ≤ V →
      ¬ChannelStepBound (betaAt L M (K j) g₀) V (Real.exp (-(m*mesh L K j))) →
      RotateSlow d (mesh L K j) R (betaAt L M (K j) g₀) V (m*mesh L K j) := by
  let r := (1 + 4*Real.exp 4*R)*m
  have hm' : m ≤ r := by unfold r; linarith [show 0 ≤ Real.exp 4*R*m by positivity]
  have hl : 1 < L := by have := hL.2; omega
  have hk : StrictMono fun j => (K j : ℕ) := fun _ _ h => hw.inputs.strictMono h
  filter_upwards [rotate_rate hL hw (hm.trans_le hm') d,rotate_decay hl hk 0 (4*m)]
    with j hj hu
  obtain ⟨p,hp,hc⟩ := hj
  rw [pow_zero,mul_one] at hu
  let a := mesh L K j
  have ha : 0 < a := mesh_pos (by omega) K j
  have ht := mul_pos hm ha
  have he : Real.exp (2*(m*a))-1 ≤ Real.exp (2*(r*a))-1 := by gcongr
  have hx := rotate_exp ht.le (by unfold a; linarith only [hu])
  have hy : 48 * Real.exp 4 * (R * (Real.exp (2*(m*a))-1)) ≤ 32*(Real.exp (2*(r*a))-1) := by
    have h := Real.add_one_le_exp (2*(r*a))
    unfold r at h
    linarith only [mul_le_mul_of_nonneg_left hx (show 0 ≤ Real.exp 4*R by positivity),h,ht,
      show 0 ≤ Real.exp 4*R*m*a by positivity]
  intro V hv
  apply rotate_predict hv (hw.inputs.beta_pos j).le ht hp
  intro n hn
  have hz : 0 ≤ rotateCost n d p := by unfold rotateCost; positivity
  refine ⟨le_trans (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_left he (by norm_num : (0:ℝ) ≤ 32)) hz) (hc n hn),?_⟩
  have hs := hc n hn
  change 32 * (Real.exp (2*(r*a))-1) * rotateCost n d p ≤ 1 at hs
  have hw' : 0 ≤ Real.exp (2*(r*a))-1 :=
    sub_nonneg.mpr (Real.one_le_exp_iff.mpr (by have := hm.trans_le hm'; positivity))
  have hmul := mul_le_mul_of_nonneg_left (Real.one_le_exp_iff.mpr (by norm_num : (0:ℝ) ≤ 1))
    (mul_nonneg hw' (sq_nonneg (rotatePrice n p ^ d)))
  unfold rotateCost at hs
  linarith only [hs,hmul,mul_le_mul_of_nonneg_right hy (sq_nonneg (rotatePrice n p ^ d))]

#print axioms rotate_margin
end
end GapChain.Thermal
