import WilsonSliceLog

/-!
A finite Wilson test for a factor of 257. The first alternative
allows arbitrary amplitudes including interactions between adjacent
planes. The others require only the individual savings.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Time.Shift
open Fold Wave Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] (w : Shift N) (β : ℝ)

def responds :=
  ∃ (n : ℕ) (s : Interior w n),
    (∃ t, let D := 2*s.bill β t - s.ordinary β t
          0 < D ∧ D*Real.log 257 ≤ s.charge β t (w.scaleAt β)^2) ∨
    Real.log 257 ≤ 2*s.fraction β ∨ (s.spaced ∧ Real.log 257 ≤ 4*s.fraction β)

theorem alternate_signal (h : w.responds β) :
    257 * (corr G N β (2*w.b) - w.far ct β) ≤ corr G N β (2*w.a) := by
  rw [← w.level_start,← w.level_end]
  obtain ⟨n,s,a⟩ := h
  apply le_trans (mul_le_mul_of_nonneg_left (w.decreasing β s.room) (by norm_num))
  rcases (w.level_nn β (n+1)).eq_or_lt with z|p
  · rw [← z,mul_zero]
    exact w.level_nn β _
  have r : 0 < w.level β 0 := p.trans_le (w.decreasing β (Nat.zero_le _))
  apply (Real.log_le_log_iff (mul_pos (by norm_num) p) r).mp
  rw [Real.log_mul (by norm_num) p.ne',← le_sub_iff_add_le]
  rcases a with ⟨t,pos,b⟩|b|⟨sep,b⟩
  · apply le_of_mul_le_mul_left _ pos
    exact (b.trans (s.estimate β t (w.scaleAt β))).trans
      (mul_le_mul_of_nonneg_left (w.log_budget β p) pos.le)
  · exact b.trans (s.log_test β p)
  exact b.trans (s.spaced_test β p sep)

#print axioms alternate_signal
end ObliqueWilson.Time.Shift
