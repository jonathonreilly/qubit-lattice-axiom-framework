import Thermal.LocalLevel
import Thermal.BoxLimit

namespace GapChain.Thermal
open Wilson Wilson.Assembly MeasureTheory
noncomputable section

def energyCeiling (β : ℝ) := -Real.log (min (1/2) (localRatio β / 2))

theorem ceiling_values {β : ℝ} (hb : 0 < β) :
    0 < energyCeiling β ∧ Real.exp (-energyCeiling β) < localRatio β := by
  have hp := localRatio_pos hb
  have ht : 0 < min (1/2) (localRatio β / 2) := by positivity
  unfold energyCeiling
  rw [neg_neg,Real.exp_log ht]
  exact ⟨neg_pos.mpr (Real.log_neg ht (lt_of_le_of_lt (min_le_left ..) (by norm_num))),
    lt_of_le_of_lt (min_le_right ..) (by linarith)⟩

theorem ceiling_ratio {β : ℝ} (hb : 0 < β) {R : Box} (hR : R.Valid) :
    ∃ i, Real.exp (-energyCeiling β) < ((torusData β hb).spectrum R).ratio i :=
  local_excitation hb hR (Real.exp_pos _).le
    (Real.exp_lt_one_iff.mpr (neg_neg_of_pos (ceiling_values hb).1)) (ceiling_values hb).2

theorem ceiling_gap {β : ℝ} (hb : 0 < β) {R : Box} (hR : R.Valid) :
    0 < ((torusData β hb).spectrum R).gap ∧
      ((torusData β hb).spectrum R).gap < (energyCeiling β : EReal) :=
  gap_of_ratio hR hb (ceiling_ratio hb hR)

theorem ceiling_seed {β : ℝ} (hb : 0 < β) {n : ℕ} (hn : 3 ≤ n) :
    Real.exp (-energyCeiling β * n) < (torusData β hb).seed n := by
  have hh : 3 ≤ 2*n := by omega
  obtain ⟨i,hi⟩ := ceiling_ratio hb (R := cube (2*n)) ⟨hh,hh,hh⟩
  rw [mul_comm,Real.exp_nat_mul]
  exact (pow_lt_pow_left₀ hi (Real.exp_pos _).le (by omega : n ≠ 0)).trans_le
    (((torusData β hb).spectrum (cube (2*n))).member_le hn i)

#print axioms ceiling_values
#print axioms ceiling_ratio
#print axioms ceiling_gap
#print axioms ceiling_seed
end
end GapChain.Thermal
