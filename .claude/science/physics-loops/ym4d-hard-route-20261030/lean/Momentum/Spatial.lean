import Mean
import Translates

/-! Quantitative removal of low spatial frequencies using clustering.
This step uses no joint spectral measure. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal CStarAlgebra
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Momentum
noncomputable section

def axis (a : ℝ) : Fin 3 → ℝ := ![a,0,0]

variable {σ : TupleFunctional} {hp : IsPosSemidef (reflectionForm σ)}
    {C : SystemsWithFiveBounds.LimitConstants}

abbrev shift (σ : TupleFunctional) (hp : IsPosSemidef (reflectionForm σ)) (i : ℤ) :=
  spaceShift σ hp (axis i)

abbrev back (σ : TupleFunctional) (hp : IsPosSemidef (reflectionForm σ)) (i : ℤ) :=
  spaceShift σ hp (-axis i)

abbrev screen (σ : TupleFunctional) (hp : IsPosSemidef (reflectionForm σ)) (N : ℕ) :=
  window (shift σ hp) (back σ hp) N

theorem screen_symm (hr : HasReconstruction σ hp) (N : ℕ) :
    IsSelfAdjoint (screen σ hp N) := by
  apply symmetric_window
  intro i x y
  have h := shift_pair hr (axis i) 0 x y
  rw [hr.2.2.1.2.2.2.1.map_zero,one_apply_eq_self,zero_sub] at h
  exact h

theorem screen_comm (hr : HasReconstruction σ hp) (N : ℕ) (t : ℝ≥0) :
    Commute (screen σ hp N) (timeShift σ hp t) :=
  commute_window (fun _ => hr.2.2.1.2.2.2.2.1 _ _) (fun _ => hr.2.2.1.2.2.2.2.1 _ _) _

def envelope (C : SystemsWithFiveBounds.LimitConstants) (X : Upper) (d : ℝ) :=
  amplitude C X + (radius C X)^2 * d

theorem envelope_pos (C : SystemsWithFiveBounds.LimitConstants) (X : Upper) {d : ℝ}
    (hd : 0 ≤ d) : 0 ≤ envelope C X d := by unfold envelope amplitude; positivity

theorem decay_line (hr : HasReconstruction σ hp)
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    (X : Upper) {a : ℤ → Fin 3 → ℝ} (ha : Spaced a 1) {i j : ℤ} (hij : i ≠ j) :
    let x := localState σ hp X
    ‖⟪spaceShift σ hp (a i) x,spaceShift σ hp (a j) x⟫_ℂ‖ ≤
      envelope C X (‖x‖^2) * weight (j-i) := by
  intro x
  let v := ((0:ℝ≥0):ℝ) • timeBasisVec + embedSpatial (a j - a i)
  let b := TorusMetric.euclidNormVec v
  have hp' : 1 ≤ b := (apart zero_lt_one ha hij 0).1
  have hw : (b^2)⁻¹ ≤ weight (j-i) := by
    simpa only [one_pow,inv_one,one_mul] using (apart zero_lt_one ha hij 0).2
  apply le_trans _ (mul_le_mul_of_nonneg_left hw (envelope_pos C X (sq_nonneg ‖x‖)))
  rcases le_total (radius C X) b with h|h
  · rw [shift_pair hr]
    have hh := spatial_pair hr X (a j - a i) 0
    rw [(dynamics hr).zero] at hh
    unfold x
    rw [hh,Complex.norm_real,Real.norm_eq_abs]
    refine (hc _ _ v h).2.trans (mul_le_mul_of_nonneg_right ?_ (by positivity))
    exact (le_abs_self _).trans (le_add_of_nonneg_right
      (mul_nonneg (sq_nonneg _) (sq_nonneg _)))
  · apply (norm_inner_le_norm (𝕜 := ℂ) _ _).trans
    rw [shift_norm hr,shift_norm hr,← sq,← div_eq_mul_inv]
    apply (le_div_iff₀ (sq_pos_of_pos (zero_lt_one.trans_le hp'))).mpr
    rw [mul_comm]
    exact (mul_le_mul_of_nonneg_right
      (pow_le_pow_left₀ (zero_le_one.trans hp') h 2) (sq_nonneg _)).trans
      (le_add_of_nonneg_left (abs_nonneg _))

def size (C : SystemsWithFiveBounds.LimitConstants) (X : Upper) (d : ℝ) :=
  d + envelope C X d * Excitation.cost

theorem norm_mean (hr : HasReconstruction σ hp)
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    (X : Upper) {a : ℤ → Fin 3 → ℝ} (ha : Spaced a 1) {N : ℕ} (hn : 0 < N) :
    let x := localState σ hp X
    ‖mean (fun i => spaceShift σ hp (a i)) N x‖^2 ≤ size C X (‖x‖^2) / N := by
  intro x
  let y := fun i => spaceShift σ hp (a i) x
  have h := (abs_le.mp (gram y (envelope_pos C X (sq_nonneg ‖x‖))
    (fun i => by dsimp [y]; rw [shift_norm hr])
    (fun _ _ hij => decay_line hr hc X ha hij) (line N) (fun _ => 1))).2
  have e : energy (line N) (fun _ => 1) = N := by simp [energy,count]
  rw [e] at h
  simp only [combo,one_smul] at h
  rw [mean_apply,norm_smul,Complex.norm_real,Real.norm_eq_abs,mul_pow,sq_abs]
  have hn' : 0 < (N:ℝ) := by exact_mod_cast hn
  rw [inv_pow]
  field_simp
  unfold size
  dsimp [y] at h
  linarith only [h]

theorem screen_error (hr : HasReconstruction σ hp)
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    (X : Upper) {N : ℕ} (hn : 0 < N) :
    let x := localState σ hp X
    ‖x - cut (screen σ hp N) x‖^2 ≤ 4 * size C X (‖x‖^2) / N := by
  intro x
  have hf : Spaced (fun i : ℤ => axis i) 1 := by simpa [axis] using along 1 zero_lt_one
  have hb : Spaced (fun i : ℤ => -axis i) 1 := by
    intro i j
    change _ ≤ |(-axis j - -axis i) 0|
    rw [neg_sub_neg,← neg_sub (axis j) (axis i),Pi.neg_apply,abs_neg]
    exact hf i j
  have hu : ‖mean (shift σ hp) N x‖^2 ≤ size C X (‖x‖^2) / N := norm_mean hr hc X hf hn
  have hv : ‖mean (back σ hp) N x‖^2 ≤ size C X (‖x‖^2) / N := norm_mean hr hc X hb hn
  apply (pow_le_pow_left₀ (norm_nonneg _) (cut_error (screen_symm hr N) x) 2).trans
  change ‖x - (x - (mean (shift σ hp) N x + mean (back σ hp) N x))‖^2 ≤ _
  rw [sub_sub_cancel, mul_div_assoc]
  apply (pow_le_pow_left₀ (norm_nonneg _) (norm_add_le _ _) 2).trans
  nlinarith only [hu,hv,sq_nonneg (‖mean (shift σ hp) N x‖ - ‖mean (back σ hp) N x‖)]

#print axioms screen_symm
#print axioms screen_comm
#print axioms envelope_pos
#print axioms decay_line
#print axioms norm_mean
#print axioms screen_error
end
end Momentum
