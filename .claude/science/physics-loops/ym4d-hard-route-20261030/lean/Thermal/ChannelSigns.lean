import Thermal.ChannelFaces
import Thermal.Mismatch

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ}

open Wilson

def channelFlat (V : ℕ) (g : SU2) : ChannelSpace V :=
  fun _ => (fun _ => 1,fun _ => g)

theorem channel_flat (i : Fin V) {g h : SU2} {z : ChannelSpace V}
    (hl : z ((finRotate V).symm i) = channelFlat V g ((finRotate V).symm i))
    (hr : z i = channelFlat V h i) (β : ℝ) :
    channelBond β i z = Real.exp (-β*((V:ℝ)^3*3*(1-halfTrace (h*g⁻¹)))) := by
  have hc : closingCut zeroFlux i = zeroFlux := by simp [closingCut]
  unfold channelBond
  rw [hl,hr,hc,rectFlip_zero]
  have hh : Fintype.card (RectSite (fun _ => V) × spatialAxis) = V^3*3 := channel_links V
  simp only [rectTemporal,channelFlat,rectGauge,ContinuousMap.coe_mk,
    one_mul,inv_one,mul_one,Finset.sum_const,Finset.card_univ,hh,nsmul_eq_mul]
  push_cast
  rfl

theorem channel_extreme_bond (D : Fin V → Prop) [DecidablePred D] (i : Fin V)
    (β : ℝ) (g h : SU2) (hd : halfTrace (h*g⁻¹) = -1) :
    channelBond β i (channelFill D (channelFlat V g) (channelFlat V h)) =
      if i ∈ channelCuts D then Real.exp (-6*β*V^3) else 1 := by
  have hh : halfTrace 1 = 1 := by simpa using align_self 1
  have he : halfTrace (g*h⁻¹) = -1 := by
    rw [← halfTrace_inv,mul_inv_rev,inv_inv,hd]
  let F := channelFill D (channelFlat V g) (channelFlat V h)
  have aux (a) : F a = channelFlat V (if D a then h else g) a := by
    unfold F channelFill
    split <;> rfl
  rw [channel_flat i (aux ((finRotate V).symm i)) (aux i)]
  simp only [channelCuts,Finset.mem_filter,Finset.mem_univ,true_and]
  by_cases hi : D i <;> by_cases hj : D ((finRotate V).symm i) <;>
    simp only [hi,hj,↓reduceIte,iff_self,not_true_eq_false,not_false_eq_true,
      true_iff,iff_true,mul_inv_cancel,hh,hd,he] <;> simp <;> ring

#print axioms channel_flat
#print axioms channel_extreme_bond
end
end GapChain.Thermal
