import Thermal.Centering

/-! A first excited ratio bounded below uniformly over all valid
spatial boxes, at each positive coupling parameter. -/

namespace GapChain.Thermal
open Wilson Wilson.Assembly
open scoped InnerProductSpace
noncomputable section
variable {R : Box}

def localRatio (β : ℝ) := fourWeight β * Real.exp (-4*β) * spread β

theorem localRatio_pos {β : ℝ} (hb : 0 < β) : 0 < localRatio β :=
  mul_pos (mul_pos (fourWeight_pos hb) (Real.exp_pos _)) (spread_pos β)

theorem local_level {β q : ℝ} (hb : 0 < β) (hv : R.Valid)
    (hq : 0 ≤ q) (hu : q < 1)
    (hh : ∀ i, ((torusData β hb).spectrum R).ratio i ≤ q) : localRatio β ≤ q := by
  have ht := norm_pos_iff.mpr (transfer_ne_zero β R)
  obtain ⟨u,hw⟩ := odd_bound hb hv hq hu hh
  have hm : ‖transfer β R‖ * ‖trial u‖^2 ≤ form β u u := by simpa using hw.lower 1
  obtain ⟨z⟩ := has_vertex hv
  obtain ⟨s,hs,hf⟩ := square_control z
  obtain ⟨α,ha,ho⟩ := choose_mean hw.mass (square_abs z)
  let G := centered (squareTest z) α
  let d := spread β
  have hd := spread_pos β
  have hl : d * ‖trial u‖^2 ≤ ‖trial (G*u)‖^2 :=
    variance hb.le hw.nonneg hm (z,0) (squareTest z) (square_orbit hv z) α
  have hn := (mul_pos hd hw.mass).trans_le hl
  have hx : d * ‖transfer β R‖ * ‖trial (G*u)‖^2 ≤ form β (G^2*u) (G^2*u) := by
    refine le_trans ?_ (form_square hb.le (G^2*u) u d)
    linarith only [mul_le_mul_of_nonneg_left (hw.lower G) hd.le,
      mul_le_mul_of_nonneg_left (form_le β u) (sq_nonneg d),
      mul_le_mul_of_nonneg_left hl (mul_pos hd ht).le]
  have hy := (mul_le_mul_of_nonneg_left hx
    (mul_pos (fourWeight_pos hb) (Real.exp_pos (-4*β))).le).trans
    (local_form hb hs hf ha (square_gauge z) hw.nonneg)
  rw [torusData_spectrum β hb R hv] at hh
  obtain ⟨hB,⟨t,he,hen⟩,_⟩ := (transfer_boxSpectrum β hb R hv).choose_spec
  obtain ⟨v,hv',heig,hc⟩ := slot_complement (transfer_compact β R)
    (transfer_positive hb.le R) hB he hen hq hh
  have hn' : trial u ≠ 0 := by
    have h := hw.mass
    intro hz
    simp [hz] at h
  have hm' : ‖transfer β R‖ * ‖trial u‖^2 ≤ (⟪trial u,transfer β R (trial u)⟫_ℂ).re := by
    rwa [trial_pair,Complex.ofReal_re]
  have he' := complement_change ht hu hv' heig hc hn' hm' _ ho
  rw [trial_pair,Complex.ofReal_re] at he'
  apply le_of_mul_le_mul_right _ ht
  apply le_of_mul_le_mul_right _ hn
  unfold localRatio
  dsimp only [G,d] at *
  linarith only [hy,he']

theorem local_excitation {β q : ℝ} (hb : 0 < β) (hv : R.Valid)
    (hq : 0 ≤ q) (hu : q < 1) (hl : q < localRatio β) :
    ∃ i, q < ((torusData β hb).spectrum R).ratio i := by
  by_contra! hh
  exact hl.not_ge (local_level hb hv hq hu hh)

#print axioms localRatio_pos
#print axioms local_level
#print axioms local_excitation
end
end GapChain.Thermal
