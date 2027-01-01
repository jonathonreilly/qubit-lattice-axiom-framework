import Thermal.ChannelContact
import Thermal.ChannelBounds
import Thermal.ChannelPredict

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ}

theorem channel_two (D : Fin V → Prop) [DecidablePred D] {x : ℝ} (hx : 0 ≤ x)
    (hk : (channelCuts D).card ≤ 2) (z u : ChannelSpace V)
    (hc : ∀ y w i,
      let F := channelFill (n := fun _ => V) D
      let T := channelFactor β i
      (if i ∈ channelCuts D then Real.exp (-x) else 1) *
        (T (F z w) * T (F u y)) ≤ T (F z y) * T (F u w)) :
    ∀ y w : ChannelSpace V,
      let W := channelWeight β V
      let F := channelFill (n := fun _ => V) D
      Real.exp (-(2*x)) * (W (F z w) * W (F u y)) ≤ W (F z y) * W (F u w) := by
  intro y w
  let F := channelFill (n := fun _ => V) D
  let e := Real.exp (-x)
  let r (i : Fin V) := if i ∈ channelCuts D then e else 1
  have hr (i) : 0 ≤ r i := by unfold r e; split <;> positivity
  have hl : Real.exp (-(2*x)) ≤ ∏ i, r i := by
    have he : (∏ i, r i) = e^(channelCuts D).card := by
      unfold r
      rw [← Finset.prod_filter,Finset.prod_const]
      simp
    have hn : e ≤ 1 := Real.exp_le_one_iff.mpr (neg_nonpos.mpr hx)
    rw [he,show -(2*x) = 2*(-x) by ring,two_mul,Real.exp_add,← sq]
    exact pow_le_pow_of_le_one (Real.exp_pos _).le hn hk
  dsimp only
  refine (mul_le_mul_of_nonneg_right hl (mul_nonneg (jointDensity_pos ..).le
    (jointDensity_pos ..).le)).trans ?_
  change (∏ i, r i) * ((∏ i, channelFactor β i (F z w)) * ∏ i, channelFactor β i (F u y)) ≤
    (∏ i, channelFactor β i (F z y)) * ∏ i, channelFactor β i (F u w)
  rw [← Finset.prod_mul_distrib,← Finset.prod_mul_distrib,← Finset.prod_mul_distrib]
  exact Finset.prod_le_prod (fun i _ => mul_nonneg (hr i)
    (mul_nonneg (channel_factor_pos ..).le (channel_factor_pos ..).le))
    (fun i _ => hc y w i)

theorem channel_area (D : Fin V → Prop) [DecidablePred D] (hb : 0 ≤ β)
    (hk : (channelCuts D).card ≤ 2) : ChannelRatio D β (Real.exp (-24*β*V^3)) := by
  intro z u
  rw [show (-24:ℝ)*β*V^3 = -(2*(12*β*V^3)) by ring]
  apply channel_two D (by positivity) hk z u
  rw [show -(12*β*V^3) = -12*β*V^3 by ring]
  exact channel_contact D hb z u

theorem channel_cube_step (hv : 2 ≤ V) (hb : 0 < β) :
    ChannelStepBound β V (1 - Real.exp (-24*β*V^3)) := by
  have : NeZero V := ⟨by omega⟩
  have hn : Real.exp (-24*β*V^3) < 1 := Real.exp_lt_one_iff.mpr (by
    have h : 0 < (24:ℝ)*β*V^3 := by positivity
    linarith)
  intro b k G hg
  exact channel_minor_predict hv (channel_area _ hb.le (channel_cuts b k)) hn
    (fun z u hu => hg.1 z u (fun i hi => hu i (by unfold channelInside; omega))) hg.2

theorem channel_cube_floor (hv : 2 ≤ V) (hb : 0 < β) :
    let c := Real.exp (-24*β*V^3)
    ChannelFloor β V (c/(2-c)) := by
  let c := Real.exp (-24*β*V^3)
  have h : 0 < (24:ℝ)*β*V^3 := by positivity
  have hc : c < 1 := Real.exp_lt_one_iff.mpr (by linarith)
  have hp : 0 < c := Real.exp_pos _
  have hh := channel_step_floor hv (sub_pos.mpr hc) (by linarith) (channel_cube_step hv hb)
  rwa [show 1-(1-c) = c by ring,show 1+(1-c) = 2-c by ring] at hh

#print axioms channel_two
#print axioms channel_area
#print axioms channel_cube_step
#print axioms channel_cube_floor
end
end GapChain.Thermal
