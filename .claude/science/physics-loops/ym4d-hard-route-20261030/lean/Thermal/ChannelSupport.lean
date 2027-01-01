import Thermal.ChannelColumn

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ}

variable {s : Finset (ChannelLinks V)}

def channelInterior (s : Finset (ChannelLinks V)) (x : RectSite (fun _ => V)) :=
  ∀ e : ChannelLinks V, e.1 = x ∨ rectStep e.1 e.2 = x → e ∈ s

/-- Any selection of times can be read. A temporal link can be
read at a site if all its incident spatial labels were selected. -/
def ChannelSupport (s : Finset (ChannelLinks V)) (g : C(ChannelSpace V,ℝ)) :=
  ∀ z u : ChannelSpace V, (∀ i, (∀ e ∈ s, (z i).2 e = (u i).2 e) ∧
    ∀ x, channelInterior s x → (z i).1 x = (u i).1 x) → g z = g u

theorem channel_splice {g : C(ChannelSpace V,ℝ)} (hg : ChannelSupport s g)
    (D : Fin V → Prop) [DecidablePred D] (z u : ChannelSpace V) :
    ∃ v, ChannelAgree D s z v ∧ g v = g u := by
  classical
  let v : ChannelSpace V := fun i =>
    (fun x => if channelInterior s x then (u i).1 x else (z i).1 x,
     fun e => if e ∈ s then (u i).2 e else (z i).2 e)
  refine ⟨v,?_,hg v u ?_⟩
  · intro i _ e he
    have h₁ : ¬channelInterior s e.1 := fun h => he (h e (.inl rfl))
    have h₂ : ¬channelInterior s (rectStep e.1 e.2) := fun h => he (h e (.inr rfl))
    unfold channelBorder
    split <;> simp only [rectGauge,ContinuousMap.coe_mk,v,if_neg he,if_neg h₁,if_neg h₂]
  intro i
  exact ⟨fun e he => if_pos he,fun x hx => if_pos hx⟩

theorem channel_local_poincare (hv : 2 ≤ V) {b : ZMod V} {k : ℕ} {g H : C(ChannelSpace V,ℝ)}
    (hb : 0 ≤ β) (hg : ChannelSupport s g) (hz : (∫ z, g z ∂channelLaw β V) = 0)
    (hh : ChannelMajorant (channelInside (channelRadius b) (k+1)) β g H) :
    2 * Real.exp (-8*β*s.card) * channelForm (channelLaw β V) g g ≤ ∫ z, H z ∂channelLaw β V := by
  have : NeZero V := ⟨by omega⟩
  refine channel_spread hv hz ?_
  intro z u
  obtain ⟨v,hv',he⟩ := channel_splice hg (channelInside (channelRadius b) (k+1)) z u
  rw [← he]
  exact channel_column_bound hb hh hv'

#print axioms channel_splice
#print axioms channel_local_poincare
end
end GapChain.Thermal
