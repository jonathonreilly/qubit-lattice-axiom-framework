import Thermal.RotateField

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V p n d : ℕ} {β : ℝ} {b : ZMod V} {k : ℕ}
  {g H : C(ChannelSpace V,ℝ)}

/-- Globally accessible by spatial rotations. The active support may depend
on the background, and the summands in the degree condition may overlap. -/
def RotateTest (n d : ℕ) (g : C(ChannelSpace V,ℝ)) :=
  ∀ z, let f := fun x => g (rotateField z x)
       RotateDegree d f ∧ RotateLinear f ∧
       (∃ s, s.card ≤ n ∧ RotateReads s f) ∧ ∀ u, ∃ x, f x = g u

theorem rotate_local [NeZero V] (hb : 0 ≤ β)
    (hh : ChannelMajorant (channelInside (channelRadius b) (k+1)) β g H)
    (hp : 24*β*d ≤ 2^p) (z : ChannelSpace V) (x : RotateIndex V → SU2)
    (hx : RotateNear p d x) :
    (g (rotateField z x) - g z)^2 ≤ Real.exp 1 * H z := by
  let D := channelInside (channelRadius b) (k+1)
  obtain ⟨hc,s,hs,ha⟩ := rotate_field D z hx
  have hr := rotate_ratio hb hc ha (channel_cuts b k)
  have ht := channel_single_bound (Real.exp_pos _).le hr hh
  have hu : 24*β*s.card/2^p ≤ 1 := by
    rw [div_le_iff₀ (by positivity),one_mul]
    exact le_trans (mul_le_mul_of_nonneg_left (by exact_mod_cast hs) (by positivity)) hp
  rw [← div_le_iff₀' (Real.exp_pos _),div_eq_inv_mul,← Real.exp_neg]
  exact le_trans (mul_le_mul_of_nonneg_right
    (Real.exp_le_exp.mpr (neg_le_neg hu)) (sq_nonneg _)) ht

theorem rotate_change [NeZero V] (hb : 0 ≤ β)
    (hh : ChannelMajorant (channelInside (channelRadius b) (k+1)) β g H)
    (hp : 24*β*d ≤ 2^p) (hg : RotateTest n d g) (z u : ChannelSpace V) :
    (g u - g z)^2 ≤ (rotatePrice n p ^ d)^2 * (Real.exp 1 * H z) := by
  obtain ⟨hd,hl,⟨s,hs,hf⟩,ha⟩ := hg z
  obtain ⟨x,hx⟩ := ha u
  have he : 0 ≤ Real.exp 1 * H z :=
    le_trans (sq_nonneg _) (rotate_local hb hh hp z 1 (by
      clear hd hl hs hf ha hx hp hg
      induction d with
      | zero => exact .start
      | succ d ih => exact .stay ih))
  have hz : 0 ≤ rotatePrice s.card p := zero_le_one.trans (rotate_price ..)
  have hn : rotatePrice s.card p ≤ rotatePrice n p := by
    unfold rotatePrice
    gcongr
  have ht := rotate_spread hd hl hf (Real.sqrt_nonneg (Real.exp 1 * H z))
    (p := p) (fun v hv => by
      rw [rotate_one]
      exact Real.le_sqrt_of_sq_le (by rw [sq_abs]; exact rotate_local hb hh hp z v hv)) x
  change g (rotateField z x) = g u at hx
  rw [hx,rotate_one] at ht
  have ha' := pow_le_pow_left₀ (abs_nonneg _) ht 2
  rw [sq_abs,mul_pow,Real.sq_sqrt he] at ha'
  exact le_trans ha' (mul_le_mul_of_nonneg_right
    (pow_le_pow_left₀ (pow_nonneg hz _) (pow_le_pow_left₀ hz hn _) _) he)

def rotateCost (n d p : ℕ) := (rotatePrice n p ^ d)^2 * Real.exp 1

theorem rotate_poincare (hv : 2 ≤ V) (hb : 0 ≤ β)
    (hh : ChannelMajorant (channelInside (channelRadius b) (k+1)) β g H)
    (hp : 24*β*d ≤ 2^p) (hg : RotateTest n d g)
    (hz : (∫ z, g z ∂channelLaw β V) = 0) :
    2 / rotateCost n d p * channelForm (channelLaw β V) g g ≤ ∫ z, H z ∂channelLaw β V := by
  have : NeZero V := ⟨by omega⟩
  rw [div_eq_mul_inv]
  refine channel_spread hv hz ?_
  intro z u
  rw [← div_eq_inv_mul,div_le_iff₀ (by
    have ht : 0 < rotatePrice n p := lt_of_lt_of_le zero_lt_one (rotate_price ..)
    unfold rotateCost
    positivity)]
  exact (rotate_change hb hh hp hg z u).trans_eq (by unfold rotateCost; ring)

#print axioms rotate_local
#print axioms rotate_change
#print axioms rotate_poincare
end
end GapChain.Thermal
