import Thermal.ChannelArea
import Thermal.ChannelEdge
import Thermal.ChannelSingle

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V : ℕ} {β : ℝ}

variable {D : Fin V → Prop} [DecidablePred D] {s : Finset (ChannelLinks V)} {z u : ChannelSpace V}

theorem channel_column_ratio (h : ChannelAgree D s z u) (hb : 0 ≤ β)
    (hk : (channelCuts D).card ≤ 2) :
    ChannelPairRatio D β (Real.exp (-8*β*s.card)) z u := by
  rw [show (-8:ℝ)*β*s.card = -(2*(4*β*s.card)) by ring]
  apply channel_two D (by positivity) hk z u
  intro y w i
  apply channel_contact_of_bond
  intro hi
  let F := channelFill (n := fun _ => V) D
  let B := channelBond β i
  have hg : ChannelAgree D s u z := fun j hj b he => (h j hj b he).symm
  have hh := mul_le_mul (channel_edge_bond hg hb i hi y) (channel_edge_bond h hb i hi w)
    (mul_nonneg (Real.exp_pos _).le (Real.exp_pos _).le) (Real.exp_pos _).le
  change Real.exp (-(4*β*s.card)) * (B (F z w) * B (F u y)) ≤ B (F z y) * B (F u w)
  rw [show -(4*β*s.card) = -2*β*s.card + -2*β*s.card by ring,Real.exp_add,
    mul_comm (B (F z w)),mul_mul_mul_comm]
  exact hh

theorem channel_column_bound [NeZero V] {b : ZMod V} {k : ℕ} {g H : C(ChannelSpace V,ℝ)}
    (hb : 0 ≤ β) (hh : ChannelMajorant (channelInside (channelRadius b) (k+1)) β g H)
    (h : ChannelAgree (channelInside (channelRadius b) (k+1)) s z u) :
    Real.exp (-8*β*s.card) * (g u - g z)^2 ≤ H z :=
  channel_single_bound (Real.exp_pos _).le (channel_column_ratio h hb (channel_cuts b k)) hh

theorem channel_cube_poincare (hv : 2 ≤ V) (hb : 0 ≤ β) :
    ChannelPoincare β V (2 * Real.exp (-24*β*V^3)) := by
  have : NeZero V := ⟨by omega⟩
  intro b k g H hg hh
  apply channel_spread hv hg.2
  exact fun z u => channel_single_bound (Real.exp_pos _).le
    (show ChannelPairRatio _ _ _ _ _ from channel_area _ hb (channel_cuts b k) z u) hh

#print axioms channel_column_ratio
#print axioms channel_column_bound
#print axioms channel_cube_poincare
end
end GapChain.Thermal
