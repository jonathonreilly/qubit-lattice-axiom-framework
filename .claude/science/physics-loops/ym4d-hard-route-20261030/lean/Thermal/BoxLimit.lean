import Thermal.Slow
import Thermal.WilsonGap

/-! The ordinary transfer gap in lattice units is positive at every
finite β > 0 and goes to zero when β grows on a fixed spatial box. -/

namespace GapChain.Thermal
open Wilson Wilson.Assembly Filter
noncomputable section

theorem positive_box_gap {β : ℝ} (hb : 0 < β) {R : Box} (hR : R.Valid) :
    0 < ((torusData β hb).spectrum R).gap := by
  let B := (torusData β hb).spectrum R
  let r := fraction (minor β R)
  have hr : 0 < r := (fraction_bounds hb R).1
  have hh := B.gap_of_pow_bound (N := 1) zero_lt_one (q := Real.exp (-r))
    (fun i => by rw [pow_one]; exact finite_below hb hR i)
  rw [if_neg (Real.exp_pos _).ne',one_div,Real.log_inv,Real.log_exp,neg_neg,
    Nat.cast_one,div_one] at hh
  exact lt_of_lt_of_le (by exact_mod_cast hr : (0:EReal) < (r:EReal)) hh

theorem gap_of_ratio {R : Box} (hR : R.Valid) {β : ℝ} (hb : 0 < β) {ε : ℝ}
    (h : ∃ i, Real.exp (-ε) < ((torusData β hb).spectrum R).ratio i) :
    0 < ((torusData β hb).spectrum R).gap ∧
      ((torusData β hb).spectrum R).gap < (ε : EReal) := by
  obtain ⟨i,hi⟩ := h
  let B := (torusData β hb).spectrum R
  have hp : 0 < B.ratio i := (Real.exp_pos _).trans hi
  refine ⟨positive_box_gap hb hR,?_⟩
  change B.gap < _
  unfold BoxSpectrum.gap
  refine lt_of_le_of_lt (iInf_le _ i) ?_
  rw [if_pos hp,EReal.coe_lt_coe_iff,one_div,Real.log_inv]
  exact neg_lt.mp ((Real.lt_log_iff_exp_lt hp).mpr hi)

theorem fixed_box_limit {R : Box} (hR : R.Valid) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ β : ℝ in atTop, ∀ hb : 0 < β,
      0 < ((torusData β hb).spectrum R).gap ∧
        ((torusData β hb).spectrum R).gap < (ε : EReal) := by
  filter_upwards [slow_ratio hR hε] with β hh
  exact fun hb => gap_of_ratio hR hb (hh hb)

#print axioms gap_of_ratio
#print axioms positive_box_gap
#print axioms fixed_box_limit
end
end GapChain.Thermal
