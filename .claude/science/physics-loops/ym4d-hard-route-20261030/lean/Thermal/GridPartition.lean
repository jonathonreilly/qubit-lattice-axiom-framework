import Thermal.LinkBall

/-! A lower bound on log Z of order minus the spacetime volume
times log β. All four periods may vary. -/

namespace GapChain.Thermal
open Wilson MeasureTheory Set
noncomputable section

theorem multiply_cost (x y : SU2) : loss (x*y) 1 ≤ 2 * (loss x 1 + loss y 1) := by
  have h := loss_path 1 (x*y) y 1
  rw [show loss (x*y) y = loss x 1 by simp [loss]] at h
  linarith

theorem bounded_face {β : ℝ} (hβ : 0 ≤ β) {N : Sides} {U : Config N}
    (h : ∀ e, U e ∈ smallLink β) (p : Face N) : β * (1 - faceTrace U p) ≤ 32 := by
  have hu (e) : β * loss (U e) 1 ≤ 2 := h e
  have hv (e) : β * loss (U e)⁻¹ 1 ≤ 2 := by
    simpa [loss,halfTrace_inv] using hu e
  have ha (x y : SU2) (hx : β * loss x 1 ≤ 2) (hy : β * loss y 1 ≤ 2) :
      β * loss (x*y) 1 ≤ 8 := by
    linarith only [hx,hy,mul_le_mul_of_nonneg_left (multiply_cost x y) hβ]
  let x := U (p.1,p.2.val.1) * U (step p.1 p.2.val.1,p.2.val.2)
  let y := (U (step p.1 p.2.val.2,p.2.val.1))⁻¹ * (U (p.1,p.2.val.2))⁻¹
  have hx : β * loss x 1 ≤ 8 := ha _ _ (hu _) (hu _)
  have hy : β * loss y 1 ≤ 8 := ha _ _ (hv _) (hv _)
  have he : 1 - faceTrace U p = loss (x*y) 1 := by simp [loss,x,y,faceTrace,transport,mul_assoc]
  rw [he]
  linarith only [hx,hy,mul_le_mul_of_nonneg_left (multiply_cost x y) hβ]

theorem bounded_action {β : ℝ} (hβ : 0 ≤ β) {N : Sides} {U : Config N}
    (h : ∀ e, U e ∈ smallLink β) : β * action U ≤ 192 * Fintype.card (Site N) := by
  have hh := Finset.sum_le_sum (s := Finset.univ) (fun p _ => bounded_face hβ h p)
  rw [← Finset.mul_sum,Finset.sum_const,Finset.card_univ,nsmul_eq_mul] at hh
  have hf : Fintype.card (Face N) = Fintype.card (Site N) * 12 := by
    unfold Face
    rw [Fintype.card_prod,show Fintype.card OrderedPlane = 12 by decide +kernel]
  rw [hf] at hh
  push_cast at hh
  unfold action
  linarith only [hh]

theorem grid_partition {β : ℝ} (hβ : 1 ≤ β) (hl : 1 ≤ Real.log β) (N : Sides) :
    Real.exp (-352 * Fintype.card (Site N) * Real.log β) ≤ partition β N := by
  let A : Set (Config N) := univ.pi (fun _ => smallLink β)
  let v := (Fintype.card (Site N):ℝ)
  let r := Real.exp (-192*v)
  have hm : MeasurableSet A := MeasurableSet.univ_pi (fun _ => measurable_smallLink _)
  have hp : (haar N).real A = linkHaar.real (smallLink β) ^ Fintype.card (Link N) := by
    unfold A haar
    rw [measureReal_def,Measure.pi_pi,Finset.prod_const,Finset.card_univ,ENNReal.toReal_pow]
    rfl
  have he := integral_indicator (μ := haar N) (f := fun _ => r) hm
  rw [setIntegral_const,hp,smul_eq_mul] at he
  refine le_trans ?_ (he.ge.trans (integral_mono ((integrable_const r).indicator hm)
    (integrable_density β N) ?_))
  · refine le_trans ?_ (mul_le_mul_of_nonneg_right
      (pow_le_pow_left₀ (Real.exp_pos _).le (grid_mass hβ hl) _) (Real.exp_pos _).le)
    unfold r v Link
    rw [Fintype.card_prod,show Fintype.card Dir = 4 by decide,← Real.exp_nat_mul,
      ← Real.exp_add,Real.exp_le_exp]
    push_cast
    linarith only [mul_le_mul_of_nonneg_left hl (Nat.cast_nonneg (α := ℝ) (Fintype.card (Site N)))]
  · intro U
    by_cases hu : U ∈ A
    · rw [indicator_of_mem hu]
      exact Real.exp_le_exp.mpr (by
        unfold v
        linarith only [bounded_action (by linarith : 0 ≤ β) (U := U) (fun e => hu e (mem_univ _))])
    · rw [indicator_of_notMem hu]
      exact (Real.exp_pos _).le

#print axioms multiply_cost
#print axioms bounded_face
#print axioms bounded_action
#print axioms grid_partition
end
end GapChain.Thermal
