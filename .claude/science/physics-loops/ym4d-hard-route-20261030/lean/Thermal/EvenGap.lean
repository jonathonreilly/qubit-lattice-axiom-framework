import Thermal.EvenSpectrum
import Thermal.BoxLimit

/-! Up to the sheet rate it suffices to bound the real quadratic
form on the centre-invariant complement of the vacuum. -/

namespace GapChain.Thermal
open Wilson Wilson.Assembly MeasureTheory
open scoped InnerProductSpace
noncomputable section
variable {R : Box} {β r : ℝ} {L : ℕ}

def evenBound (β r : ℝ) (u : C(Slice R, ℝ)) : Prop :=
  ∀ f : C(Slice R, ℝ), (∀ b x, f (seam R b * x) = f x) →
    (∫ x, u x * f x ∂sliceHaar R) = 0 →
    form β f f ≤ Real.exp (-r) * ‖transfer β R‖ * ‖trial f‖^2

theorem self_mode {l : ℝ} {f : C(Slice R, ℝ)} (h : realMode β l f) :
    form β f f = l * ‖trial f‖^2 := by
  rw [mode_form h,trial_norm]
  simp only [sq]

theorem even_of_gap (hb : 0 < β) (hv : R.Valid) (hr : 0 < r)
    {u : C(Slice R, ℝ)} (hu : realMode β ‖transfer β R‖ u) (hm : 0 < ‖trial u‖^2)
    (hg : (r:EReal) ≤ ((torusData β hb).spectrum R).gap) :
    evenBound β r u := by
  have h : ∀ j, ((torusData β hb).spectrum R).ratio j ≤ Real.exp (-r) := by
    intro j
    by_contra! hh
    exact hg.not_gt (gap_of_ratio hv hb ⟨j,hh⟩).2
  rw [torusData_spectrum β hb _ hv] at h
  obtain ⟨hB,⟨t,he,hen⟩,_⟩ := (transfer_boxSpectrum β hb R hv).choose_spec
  obtain ⟨v,hv',heig,hc⟩ := slot_complement (transfer_compact β R)
    (transfer_positive hb.le R) hB he hen (Real.exp_pos _).le h
  have ht := norm_pos_iff.mpr (transfer_ne_zero β R)
  have hn : trial u ≠ 0 := by intro hz; simp [hz] at hm
  have hx : ‖transfer β R‖ * ‖trial u‖^2 ≤ (⟪trial u,transfer β R (trial u)⟫_ℂ).re := by
    rw [trial_pair,Complex.ofReal_re,self_mode hu]
  intro f _ ho
  have hz : ⟪trial u,trial f⟫_ℂ = 0 := by rw [trial_inner,ho,Complex.ofReal_zero]
  have hh := complement_change ht (Real.exp_lt_one_iff.mpr (by linarith : -r < 0))
    hv' heig hc hn hx _ hz
  rwa [trial_pair,Complex.ofReal_re] at hh

theorem gap_of_even (hb : 0 < β) (hL : 3 ≤ L) (hr : r ≤ sheetRate β L)
    {u : C(Slice (cube L), ℝ)} (hu : realMode β ‖transfer β (cube L)‖ u)
    (h : evenBound β r u) : (r:EReal) ≤ ((torusData β hb).spectrum (cube L)).gap := by
  let B := (torusData β hb).spectrum (cube L)
  have he (j : ℕ) : B.ratio j ^ 1 ≤ Real.exp (-r) := by
    rw [pow_one]
    by_contra! hn
    obtain ⟨f,hf,hp,hs,ho⟩ := slow_even hb hL j ((Real.exp_le_exp.mpr (neg_le_neg hr)).trans_lt hn)
    have hh := h f hs (ho u hu)
    rw [self_mode hf] at hh
    exact (mul_lt_mul_of_pos_right (mul_lt_mul_of_pos_right hn
      (norm_pos_iff.mpr (transfer_ne_zero β (cube L)))) hp).not_ge hh
  have hg := B.gap_of_pow_bound zero_lt_one he
  rw [if_neg (Real.exp_pos _).ne',one_div,Real.log_inv,Real.log_exp,neg_neg,
    Nat.cast_one,div_one] at hg
  exact hg

theorem even_gap_iff (hb : 0 < β) (hL : 3 ≤ L) (hr : 0 < r) (hs : r ≤ sheetRate β L)
    {u : C(Slice (cube L), ℝ)} (hu : realMode β ‖transfer β (cube L)‖ u)
    (hm : 0 < ‖trial u‖^2) :
    (r:EReal) ≤ ((torusData β hb).spectrum (cube L)).gap ↔ evenBound β r u :=
  ⟨even_of_gap hb ⟨hL,hL,hL⟩ hr hu hm,gap_of_even hb hL hs hu⟩

#print axioms self_mode
#print axioms even_of_gap
#print axioms gap_of_even
#print axioms even_gap_iff
end
end GapChain.Thermal
