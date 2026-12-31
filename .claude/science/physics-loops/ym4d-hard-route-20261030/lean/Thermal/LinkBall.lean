import Thermal.LinkGrid

/-! Give an explicit Haar mass to the link neighborhood used in
the partition estimate. No regularity of the cell choice is used. -/

namespace GapChain.Thermal
open Wilson Set MeasureTheory
noncomputable section

def smallLink (β : ℝ) := {x : SU2 | β * loss x 1 ≤ 2}

theorem measurable_smallLink (β : ℝ) : MeasurableSet (smallLink β) :=
  (isClosed_le (continuous_const.mul (loss_cont.comp
    (show Continuous (fun x : SU2 => (x,(1:SU2))) by fun_prop))) continuous_const).measurableSet

theorem grid_cover_haar {β : ℝ} (hβ : 1 ≤ β) :
    1 ≤ (2*(⌈β⌉₊:ℝ)+1)^8 * linkHaar.real (smallLink β) := by
  classical
  let g := Function.invFun (entryCode β)
  let f := (smallLink β).indicator (fun _ => (1:ℝ))
  have hf : Integrable f linkHaar := (integrable_const _).indicator (measurable_smallLink β)
  have hi (i : cells β) (_ : i ∈ Finset.univ) :
      Integrable (fun x => f ((g i)⁻¹*x)) linkHaar :=
    memLp_one_iff_integrable.mp ((memLp_one_iff_integrable.mpr hf).comp_measurePreserving
      (measurePreserving_mul_left linkHaar (g i)⁻¹))
  have ht : (∫ x, f x ∂linkHaar) = linkHaar.real (smallLink β) := by
    unfold f
    rw [integral_indicator (measurable_smallLink β),setIntegral_const,smul_eq_mul,mul_one]
  have h (x : SU2) : 1 ≤ ∑ i, f ((g i)⁻¹*x) := by
    let j := entryCode β x
    have hc : entryCode β x = entryCode β (g j) :=
      (Function.invFun_eq (f := entryCode β) (show j ∈ range (entryCode β) from ⟨x,rfl⟩)).symm
    have he : (g j)⁻¹*x ∈ smallLink β := by
      change β * (1 - halfTrace (_ * (1 : SU2)⁻¹)) ≤ 2
      rw [inv_one,mul_one,show halfTrace ((g j)⁻¹*x) = halfTrace (x*(g j)⁻¹) from
        congrArg (fun z : ℂ => z.re / 2) (tr_cycle _ _)]
      exact pair_loss hβ hc
    refine le_trans ?_ (Finset.single_le_sum (f := fun i => f ((g i)⁻¹*x))
      (fun i _ => indicator_nonneg (fun _ _ => zero_le_one) _) (Finset.mem_univ j))
    exact (indicator_of_mem he (fun _ => (1:ℝ))).ge
  have hh := integral_mono (integrable_const (1:ℝ))
    (integrable_finsetSum _ hi) h
  rw [integral_finsetSum _ hi] at hh
  simp only [integral_mul_left_eq_self f,ht,Finset.sum_const,Finset.card_univ,nsmul_eq_mul,
    integral_const,probReal_univ,one_smul] at hh
  have hcard : Fintype.card (cells β) = (2*⌈β⌉₊+1)^8 := by
    simp [cells,bins]
    ring
  rw [hcard] at hh
  push_cast at hh
  exact hh

theorem grid_mass {β : ℝ} (hβ : 1 ≤ β) (hl : 1 ≤ Real.log β) :
    Real.exp (-40 * Real.log β) ≤ linkHaar.real (smallLink β) := by
  have hh := grid_cover_haar hβ
  have hp : 0 < (2*(⌈β⌉₊:ℝ)+1)^8 := by positivity
  apply le_of_mul_le_mul_left _ hp
  refine le_trans ?_ hh
  have he : 2*(⌈β⌉₊:ℝ)+1 ≤ 5*β := by linarith [Nat.ceil_lt_add_one (by linarith : 0 ≤ β)]
  have hx := Real.log_le_log (by positivity) he
  rw [Real.log_mul (by norm_num) (by linarith)] at hx
  rw [← Real.log_le_log_iff (by positivity) zero_lt_one,Real.log_mul hp.ne'
    (Real.exp_pos _).ne',Real.log_pow,Real.log_exp,Real.log_one]
  push_cast
  linarith [Real.log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 5)]

#print axioms measurable_smallLink
#print axioms grid_cover_haar
#print axioms grid_mass
end
end GapChain.Thermal
