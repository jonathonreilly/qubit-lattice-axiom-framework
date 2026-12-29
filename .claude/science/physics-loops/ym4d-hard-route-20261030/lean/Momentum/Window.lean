import Mathlib

/-! Spatial windows via the positive part of a self-adjoint operator.
The operator can be built entirely from spatial translations. -/

open scoped InnerProductSpace NNReal CStarAlgebra
namespace Momentum
noncomputable section

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [CompleteSpace E]

def band (B : E →L[ℂ] E) : Submodule ℂ E := LinearMap.ker (B⁻).toLinearMap

def cut (B : E →L[ℂ] E) : E →L[ℂ] E := B⁺

theorem closed_band (B : E →L[ℂ] E) : IsClosed (band B : Set E) :=
  (B⁻).isClosed_ker

theorem cut_mem (B : E →L[ℂ] E) (x : E) : cut B x ∈ band B := by
  change (B⁻ * B⁺) x = 0
  rw [CFC.negPart_mul_posPart]
  rfl

theorem stable {B V : E →L[ℂ] E} (h : Commute B V)
    {x : E} (hx : x ∈ band B) : V x ∈ band B := by
  have hc : Commute B⁻ V := by
    rw [CFC.negPart_def]
    exact h.cfcₙ_real _
  change B⁻ x = 0 at hx
  change (B⁻ * V) x = 0
  rw [hc.eq]
  change V (B⁻ x) = 0
  rw [hx,map_zero]

theorem sign_on_band {B : E →L[ℂ] E} (hb : IsSelfAdjoint B)
    {x : E} (hx : x ∈ band B) : 0 ≤ (⟪x,B x⟫_ℂ).re := by
  have hp := (ContinuousLinearMap.nonneg_iff_isPositive _).mp (CFC.posPart_nonneg B)
  change B⁻ x = 0 at hx
  have e : B x = B⁺ x := by
    have eq := congrArg (fun V : E →L[ℂ] E => V x) (CFC.posPart_sub_negPart B hb)
    change B⁺ x - B⁻ x = B x at eq
    rw [hx,sub_zero] at eq
    exact eq.symm
  rw [e]
  exact hp.re_inner_nonneg_right x

theorem cut_error {B : E →L[ℂ] E} (hb : IsSelfAdjoint B) (x : E) :
    ‖x - cut B x‖ ≤ ‖x - B x‖ := by
  have hn := (ContinuousLinearMap.nonneg_iff_isPositive _).mp (CFC.negPart_nonneg B)
  have ho : ⟪B⁺ x,B⁻ x⟫_ℂ = 0 := by
    have e : B⁻ (B⁺ x) = 0 := cut_mem B x
    have eq : ⟪B⁻ (B⁺ x),x⟫_ℂ = ⟪B⁺ x,B⁻ x⟫_ℂ := hn.isSymmetric _ _
    rw [← eq,e,inner_zero_left]
  have he : x - B x = (x - B⁺ x) + B⁻ x := by
    have heq : B⁺ x - B⁻ x = B x := by
      change (B⁺ - B⁻) x = _
      rw [CFC.posPart_sub_negPart B hb]
    rw [← heq]
    abel
  unfold cut
  apply (sq_le_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
  rw [he,norm_add_sq (𝕜 := ℂ),inner_sub_left,ho,sub_zero]
  linarith only [hn.re_inner_nonneg_right x,sq_nonneg ‖B⁻ x‖]

#print axioms closed_band
#print axioms cut_mem
#print axioms stable
#print axioms sign_on_band
#print axioms cut_error
end
end Momentum
