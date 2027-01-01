import Thermal.ChannelLimit
import Thermal.Extraction

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 1000000
open Filter Stage3 Stage3b ShortSteps Wilson.Assembly
open scoped BigOperators Topology InnerProductSpace ComplexConjugate
open YangMills YangMills.Construction TransferOperators SeparatedTuples
open ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction LimitTheorem
open InfiniteLattice

def channelShellSpace (β : ℝ) {V : ℕ} (b : ZMod V) (a i : ℕ)
    (f : C(ChannelSpace V,ℝ)) :=
  channelReads (fun x => channelRadius b x = a+i) f ∧ (∫ z, f z ∂channelLaw β V) = 0

def ChannelFloor (β : ℝ) (V : ℕ) (x : ℝ) :=
  ∀ (b : ZMod V) (a n : ℕ) P Q, ChannelSum (channelShellSpace β b a) n P Q →
    x^2 * channelForm (channelLaw β V) P P ≤ channelForm (channelLaw β V) Q Q

theorem channel_exponential {β x : ℝ} {V : ℕ} (hx : 0 ≤ x) (hp : ChannelFloor β V x) :
    Radial β V (Real.exp x) := by
  intro b a n P Q h
  have hh := hp b a n P Q h
  have he : Real.exp x - 1 ≤ (Real.exp x + 1)*x := by
    have ht := Real.add_one_le_exp (-x)
    rw [Real.exp_neg,← one_div,le_div_iff₀ (Real.exp_pos x)] at ht
    linarith
  have hl := pow_le_pow_left₀ (sub_nonneg.mpr (Real.one_le_exp_iff.mpr hx)) he 2
  rw [mul_pow] at hl
  unfold channelBalance
  exact sub_nonneg.mpr ((mul_le_mul_of_nonneg_right hl (channel_pos _ _)).trans (by
    rw [mul_assoc]
    exact mul_le_mul_of_nonneg_left hh (sq_nonneg _)))

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

def FloorAt (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) (m : ℝ) (j : ℕ) :=
  ∀ᶠ v in atTop, ChannelFloor (betaAt L M (K j) g₀)
    (volumeSide L (K j) v) (m * mesh L K j)

theorem channel_floor_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {m : ℝ} (hm : 0 < m)
    (hp : ∃ᶠ j in atTop, FloorAt L M g₀ K m j) :
    HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S) := by
  apply channel_gap hL h hm
  refine hp.mono fun j hj => ?_
  exact Filter.Eventually.mono hj fun _ hv =>
    channel_exponential (mul_pos hm (mesh_pos (by have := hL.2; omega : 0 < L) K j)).le hv

theorem channel_ceiling (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) (hr : Excitation.Rich S) :
    ∃ D : ℝ, 0 < D ∧ ∀ᶠ j in atTop, ¬FloorAt L M g₀ K D j := by
  obtain ⟨D,hd,hbad⟩ := ceiling hr.2.1 (by norm_num : (0:ℝ) < 1)
  have hd' : 0 < (D:ℝ)*1 := by positivity
  exact ⟨_,hd',not_frequently.mp fun hp => hbad (channel_floor_gap hL h hd' hp).1⟩

#print axioms channel_exponential
#print axioms channel_floor_gap
#print axioms channel_ceiling
end
end GapChain.Thermal
