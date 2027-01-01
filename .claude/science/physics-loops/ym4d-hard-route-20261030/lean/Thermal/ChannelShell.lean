import Thermal.ChannelProject

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ}

def channelStep (d : Fin V → ℕ) :=
  ∀ i, d ((finRotate V).symm i) ≤ d i + 1 ∧ d i ≤ d ((finRotate V).symm i) + 1

def channelInside (d : Fin V → ℕ) (a : ℕ) (i : Fin V) := d i < a

instance (d : Fin V → ℕ) (a : ℕ) : DecidablePred (channelInside d a) :=
  fun i => inferInstanceAs (Decidable (d i < a))

variable {d : Fin V → ℕ} {a : ℕ}

theorem channel_cross (hd : channelStep d) (β : ℝ) {z u : ChannelSpace V}
    (he : ∀ i, d i = a → z i = u i) (y w : ChannelSpace V) :
    let W := channelWeight β V
    let F := channelFill (n := fun _ => V) (channelInside d a)
    W (F z y) * W (F u w) = W (F z w) * W (F u y) := by
  dsimp only [channelWeight,jointDensity]
  rw [← Finset.prod_mul_distrib,← Finset.prod_mul_distrib]
  apply Finset.prod_congr rfl
  intro i _
  let j := (finRotate V).symm i
  have hstep : d j ≤ d i + 1 ∧ d i ≤ d j + 1 := hd i
  generalize hj : (finRotate V).symm i = j' at *
  have hdist : d j' = d j := by rw [← hj]
  by_cases hi : a ≤ d i ∧ a ≤ d j'
  · have h₁ : ¬channelInside d a i := not_lt.mpr hi.1
    have h₂ : ¬channelInside d a j' := not_lt.mpr hi.2
    simp only [channelFill,if_neg h₁,if_neg h₂]
  have hz (k : Fin V) (hk : d k ≤ a) (v : ChannelSpace V) :
      channelFill (channelInside d a) z v k = channelFill (channelInside d a) u v k := by
    unfold channelFill
    split
    · rfl
    exact he k (by unfold channelInside at *; omega)
  simp only [hz i (by omega),hz j' (by omega)]
  exact mul_comm _ _

theorem channel_shell (hd : channelStep d) (β : ℝ) {f : C(ChannelSpace V,ℝ)}
    (hf : channelReads (fun i => d i ≤ a) f) :
    channelReads (fun i => d i = a) (channelMean (channelInside d a) β f) := by
  intro z u he
  let D := channelInside d a
  let W := channelWeight β V
  let F := channelFill (n := fun _ => V) D
  have aux (g : C(ChannelSpace V,ℝ)) (hg : channelReads (fun i => d i ≤ a) g) :
      channelIntegral D β g z * W (F u u) = channelIntegral D β g u * W (F z u) := by
    unfold channelIntegral
    rw [← integral_mul_const, ← integral_mul_const]
    apply integral_congr_ae
    filter_upwards with y
    have h : g (F z y) = g (F u y) := by
      refine hg _ _ fun i hi => ?_
      dsimp only [F,D,channelFill]
      split
      · rfl
      exact he i (by unfold channelInside at *; omega)
    change W (F z y) * g (F z y) * W (F u u) = W (F u y) * g (F u y) * W (F z u)
    rw [h,mul_right_comm,mul_right_comm _ (g _),channel_cross hd β he y u,mul_comm (W (F z u))]
  have hp : 0 < W (F u u) := jointDensity_pos ..
  apply (div_eq_div_iff (channel_mass_pos D β z).ne' (channel_mass_pos D β u).ne').mpr
  apply mul_right_cancel₀ hp.ne'
  rw [mul_right_comm,aux f hf,mul_assoc _ (channelIntegral D β 1 z),aux 1 (fun _ _ _ => rfl)]
  ring

#print axioms channel_cross
#print axioms channel_shell
end
end GapChain.Thermal
