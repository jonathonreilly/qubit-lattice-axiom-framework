import Thermal.RotateFace

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V p d : ℕ}

abbrev RotateIndex (V : ℕ) := Fin V × ChannelLinks V

def rotateField (z : ChannelSpace V) (x : RotateIndex V → SU2) : ChannelSpace V :=
  fun i => ((z i).1,fun e => x (i,e) * (z i).2 e)

theorem rotate_one (z : ChannelSpace V) : rotateField z 1 = z := by
  funext i
  refine Prod.ext rfl ?_
  funext e
  exact one_mul _

theorem rotate_field (D : Fin V → Prop) [DecidablePred D] (z : ChannelSpace V)
    {x : RotateIndex V → SU2} (hx : RotateNear p d x) :
    RotateClose D p z (rotateField z x) ∧
      ∃ s : Finset (ChannelLinks V), s.card ≤ d ∧ ChannelAgree D s z (rotateField z x) := by
  obtain ⟨s,hc,hs,hh⟩ := rotate_near_support hx
  refine ⟨?_,s.image Prod.snd,Finset.card_image_le.trans hc,?_⟩
  · intro i _ e
    rw [loss_swap]
    unfold channelBorder
    split
    · simp only [rotateField,loss,mul_assoc,mul_inv_cancel,mul_one]
      exact hh _
    simp only [rectGauge,ContinuousMap.coe_mk,rotateField]
    rw [show ∀ a b c v : SU2,
        loss (a*(v*b)*c) (a*b*c) = 1-halfTrace v from by
      intro a b c v
      unfold loss
      rw [show a*(v*b)*c*(a*b*c)⁻¹ = a*v*a⁻¹ by group,halfTrace_conjugate]]
    exact hh _
  intro i _ e he
  have h (j : Fin V) : x (j,e) = 1 :=
    hs (j,e) fun hj => he (Finset.mem_image_of_mem Prod.snd hj)
  unfold channelBorder
  split <;> simp only [rectGauge,ContinuousMap.coe_mk,rotateField,h,one_mul]

#print axioms rotate_one
#print axioms rotate_field
end
end GapChain.Thermal
