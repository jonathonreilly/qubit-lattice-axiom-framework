import Thermal.ChannelForm

namespace GapChain.Thermal
open MeasureTheory
noncomputable section

variable {X : Type} [TopologicalSpace X] [CompactSpace X]
  [MeasurableSpace X] [BorelSpace X] {μ : Measure X} [IsFiniteMeasure μ]
  {n : ℕ}

/-- The Gram matrix of the family is bounded above by the identity. -/
def ChannelFrame (μ : Measure X) (S : Fin n → C(X,ℝ)) :=
  ∀ a : Fin n → ℝ, let g := ∑ i, a i • S i
                  channelForm μ g g ≤ ∑ i, (a i)^2

theorem channel_sum_pair (μ : Measure X) [IsFiniteMeasure μ] (S : Fin n → C(X,ℝ))
    (a : Fin n → ℝ) (f : C(X,ℝ)) (s : Finset (Fin n)) :
    channelForm μ (∑ i ∈ s, a i • S i) f = ∑ i ∈ s, a i * channelForm μ (S i) f := by
  induction s using Finset.induction_on with
  | empty => simp [channelForm]
  | @insert i s h ih => rw [Finset.sum_insert h,Finset.sum_insert h,channel_add,ih,channel_smul]

theorem channel_bessel {S : Fin n → C(X,ℝ)} (hs : ChannelFrame μ S)
    (f : C(X,ℝ)) : ∑ i, (channelForm μ (S i) f)^2 ≤ channelForm μ f f := by
  let a i := channelForm μ (S i) f
  let g := ∑ i, a i • S i
  have he : channelForm μ g f = ∑ i, (a i)^2 := by
    unfold g
    rw [channel_sum_pair]
    exact Finset.sum_congr rfl fun i _ => (sq _).symm
  have hh := channel_pos μ ((1:ℝ) • f - g)
  rw [channel_minus,he] at hh
  have h : channelForm μ g g ≤ ∑ i, (a i)^2 := hs a
  change ∑ i, (a i)^2 ≤ _
  linarith only [hh,h]

#print axioms channel_sum_pair
#print axioms channel_bessel
end
end GapChain.Thermal
