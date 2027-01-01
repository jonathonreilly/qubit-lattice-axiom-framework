import Thermal.ChannelCuts
import Thermal.ChannelMinor

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ}

abbrev ChannelLinks (V : ℕ) := RectSite (fun _ => V) × spatialAxis

theorem channel_links (V : ℕ) : Fintype.card (ChannelLinks V) = V^3*3 := by
  have hs : Fintype.card spatialAxis = 3 := by decide
  simp [ChannelLinks,RectSite,Fintype.card_pi,hs]

def channelBond (β : ℝ) (i : Fin V) (z : ChannelSpace V) : ℝ :=
  rectTemporal (fun _ => V) β ((z ((finRotate V).symm i)).2,
    rectGauge _ (rectFlip (closingCut zeroFlux i) (z i).2,(z i).1))

theorem channel_bond (hb : 0 ≤ β) (i : Fin V) (z : ChannelSpace V) :
    Real.exp (-6*β*V^3) ≤ channelBond β i z ∧ channelBond β i z ≤ 1 := by
  let g (b : ChannelLinks V) := rectGauge (fun _ => V)
    (rectFlip (closingCut zeroFlux i) (z i).2,(z i).1) b * ((z ((finRotate V).symm i)).2 b)⁻¹
  let A := ∑ b, (1 - Wilson.halfTrace (g b))
  have hlo : 0 ≤ A := Finset.sum_nonneg fun _ _ => sub_nonneg.mpr (Wilson.halfTrace_le_one _)
  have hhi : A ≤ ∑ _ : ChannelLinks V, (2:ℝ) := by
    refine Finset.sum_le_sum fun b _ => ?_
    have h := wilsonFace_norm (g b)
    rw [Complex.norm_real,Real.norm_eq_abs] at h
    exact (le_abs_self _).trans h
  rw [Finset.sum_const,Finset.card_univ,channel_links,nsmul_eq_mul] at hhi
  push_cast at hhi
  change Real.exp _ ≤ Real.exp (-β*A) ∧ Real.exp (-β*A) ≤ 1
  exact ⟨Real.exp_le_exp.mpr (by linarith only [mul_le_mul_of_nonneg_left hhi hb]),
    Real.exp_le_one_iff.mpr (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hb) hlo)⟩

def channelFactor (β : ℝ) (i : Fin V) (z : ChannelSpace V) : ℝ :=
  (rectHalfWeight _ β zeroFlux (z ((finRotate V).symm i)).2)^2 * channelBond β i z

theorem channel_factor_pos (β : ℝ) (i : Fin V) (z : ChannelSpace V) :
    0 < channelFactor β i z :=
  mul_pos (sq_pos_of_pos (Real.exp_pos _)) (Real.exp_pos _)

#print axioms channel_links
#print axioms channel_bond
#print axioms channel_factor_pos
end
end GapChain.Thermal
