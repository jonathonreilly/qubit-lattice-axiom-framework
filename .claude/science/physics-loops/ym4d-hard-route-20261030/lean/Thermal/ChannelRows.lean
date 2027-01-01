import Thermal.ChannelFrame

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option maxHeartbeats 500000

variable {X : Type} [TopologicalSpace X] [CompactSpace X]
  [MeasurableSpace X] [BorelSpace X] {μ : Measure X} [IsFiniteMeasure μ]
  {n : ℕ} {S : Fin n → C(X,ℝ)}

theorem channel_rows (h : ∀ i, ∑ j, |channelForm μ (S i) (S j)| ≤ 1) : ChannelFrame μ S := by
  intro a
  let g := ∑ i, a i • S i
  let b i j := |channelForm μ (S i) (S j)| * (a i)^2
  have hp (i j) :
      2 * (a i * (a j * channelForm μ (S j) (S i))) ≤ b i j + b j i := by
    unfold b
    rw [channel_comm μ (S j) (S i)]
    have h₁ := mul_nonneg (abs_nonneg (channelForm μ (S i) (S j))) (sq_nonneg (|a i|-|a j|))
    rw [sub_sq,sq_abs,sq_abs] at h₁
    have h₂ := le_abs_self (a i*(a j*channelForm μ (S i) (S j)))
    rw [abs_mul,abs_mul] at h₂
    linarith only [h₁,h₂]
  have hb : ∑ i, ∑ j, b i j ≤ ∑ i, (a i)^2 := by
    refine Finset.sum_le_sum fun i _ => ?_
    unfold b
    rw [← Finset.sum_mul]
    exact mul_le_of_le_one_left (sq_nonneg _) (h i)
  have hs : 2 * channelForm μ g g ≤ ∑ i, ∑ j, (b i j + b j i) := by
    rw [show channelForm μ g g = ∑ i, a i * channelForm μ (S i) g from
      channel_sum_pair μ S a g _,Finset.mul_sum]
    refine Finset.sum_le_sum fun i _ => ?_
    rw [channel_comm μ (S i) g,show channelForm μ g (S i) = _ from
      channel_sum_pair μ S a (S i) Finset.univ,Finset.mul_sum,Finset.mul_sum]
    exact Finset.sum_le_sum fun j _ => hp i j
  simp only [Finset.sum_add_distrib] at hs
  rw [show (∑ i, ∑ j, b j i) = ∑ j, ∑ i, b j i from Finset.sum_comm] at hs
  change channelForm μ g g ≤ _
  linarith only [hs,hb]

#print axioms channel_rows
end
end GapChain.Thermal
