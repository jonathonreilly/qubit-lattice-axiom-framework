import Shift

/-! Inverse-square clustering with common constants controls an
arbitrarily varying sequence of components. Only time differences
of raw pairings have to vanish. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

def corr (σ : TupleFunctional) (hp : IsPosSemidef (reflectionForm σ))
    (X Y : PositiveSpan) (t : ℝ≥0) (n : ℕ) : ℂ :=
  ⟪posClass σ hp X, timeShift σ hp t (spaceShift σ hp (space n) (posClass σ hp Y))⟫_ℂ

variable {σ : ℕ → TupleFunctional} {C : SystemsWithFiveBounds.LimitConstants}
    {hp : ∀ n, IsPosSemidef (reflectionForm (σ n))}

theorem base_mix (hr : ∀ n, HasReconstruction (σ n) (hp n))
    (hc : ∀ n, SystemsWithFiveBounds.InverseSquareClustering C (σ n))
    (X Y : Upper) (t : ℝ≥0) :
    Tendsto (fun n => corr (σ n) (hp n) (posTupleVec X) (posTupleVec Y) t n -
      ((σ n (push TimeAxis.timeReflection X.val) * σ n Y.val : ℝ) : ℂ)) atTop (𝓝 0) := by
  let F := push TimeAxis.timeReflection X.val
  let v (n : ℕ) := (t:ℝ) • timeBasisVec + embedSpatial (space n)
  let b (n : ℕ) := TorusMetric.euclidNormVec (v n)
  have hb : Tendsto b atTop atTop := by
    have hz : space 0 = 0 := by ext i; fin_cases i <;> simp [space]
    simpa only [hz,sub_zero] using far 0 t
  have ht : Tendsto (fun n => C.clusterConst F Y.val * (b n ^ 2)⁻¹) atTop (𝓝 0) := by
    simpa [Function.comp_def,inv_pow] using
      ((tendsto_inv_atTop_zero.comp hb).pow 2).const_mul (C.clusterConst F Y.val)
  apply tendsto_zero_iff_norm_tendsto_zero.mpr
  refine squeeze_zero' (Eventually.of_forall fun _ => norm_nonneg _) ?_ ht
  filter_upwards [hb.eventually (eventually_ge_atTop (C.clusterRadius F Y.val))] with n hn
  have he := (hr n).2.2.2 (posTupleVec X) (posTupleVec Y) t (space n)
  rw [corr,he]
  simp only [posTupleVec,reflectConj,conjugation_basisVec,pushSpan_basisVec,formalMul_basisVec,
    TupleFunctional.spanExtension,linearExtend_basisVec,← Complex.ofReal_sub,Complex.norm_real,
    Real.norm_eq_abs]
  exact (hc n F Y.val (v n) hn).2

set_option maxHeartbeats 1000000 in
theorem mix (hr : ∀ n, HasReconstruction (σ n) (hp n))
    (hc : ∀ n, SystemsWithFiveBounds.InverseSquareClustering C (σ n))
    (s t : ℝ≥0) (X Y : PositiveSpan) :
    Tendsto (fun n => corr (σ n) (hp n) X Y s n - corr (σ n) (hp n) X Y t n)
      atTop (𝓝 0) := by
  induction X using span_rule with
  | hx P =>
    induction Y using span_rule with
    | hx Q => simpa only [sub_sub_sub_cancel_right,sub_self] using
        (base_mix hr hc P Q s).sub (base_mix hr hc P Q t)
    | hz => simp [corr]
    | ha A B hA hB =>
      simp only [corr,map_add,inner_add_right,add_sub_add_comm]
      simpa only [corr,add_zero] using hA.add hB
    | hs c A hA =>
      simp only [corr,map_smul,inner_smul_right,← mul_sub]
      simpa only [corr,mul_zero] using hA.const_mul c
  | hz => simp [corr]
  | ha A B hA hB =>
    simp only [corr,map_add,inner_add_left,add_sub_add_comm]
    simpa only [corr,add_zero] using hA.add hB
  | hs c A hA =>
    simp only [corr,map_smul,inner_smul_left,← mul_sub]
    simpa only [corr,mul_zero] using hA.const_mul (starRingEnd ℂ c)

def pulse (τ : TupleFunctional) (p : IsPosSemidef (reflectionForm τ)) (Z : PositiveSpan)
    (k : ℕ) := timeShift τ p k (move (timeShift τ p) (posClass τ p Z))

theorem pulse_mix (hr : ∀ n, HasReconstruction (σ n) (hp n))
    (hc : ∀ n, SystemsWithFiveBounds.InverseSquareClustering C (σ n))
    (X Y : PositiveSpan) (k : ℕ) :
    Tendsto (fun n => ⟪pulse (σ n) (hp n) X k,
      spaceShift (σ n) (hp n) (space n) (pulse (σ n) (hp n) Y k)⟫_ℂ) atTop (𝓝 0) := by
  let t : ℝ≥0 := k + k
  let u : ℝ≥0 := 1 + 1
  have h := (mix hr hc t (t+u) X Y).sub (mix hr hc (u+t) (u+(t+u)) X Y)
  rw [sub_zero] at h
  refine h.congr fun n => ?_
  let T := timeShift (σ n) (hp n)
  let V := spaceShift (σ n) (hp n) (space n)
  let x := posClass (σ n) (hp n) X
  let y := posClass (σ n) (hp n) Y
  have d := dynamics (hr n)
  have hv (v w) : V (T v w) = T v (V w) := (time_space (hr n) _ v w).symm
  change (_ - _) - (_ - _) = ⟪T k (x - T u x), V (T k (y - T u y))⟫_ℂ
  rw [hv,d.symm,← d.add,map_sub V,hv,inner_sub_left,d.symm,
    map_sub,map_sub,inner_sub_right,inner_sub_right,
    ← d.add (k+k) u,← d.add u (k+k),← d.add u (k+k+u)]
  rfl

#print axioms base_mix
#print axioms mix
#print axioms pulse_mix
end
end Phase
