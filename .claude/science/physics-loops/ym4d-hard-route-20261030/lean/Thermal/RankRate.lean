import Thermal.RankBound

/-! A slope s at one side 2n can give a rate of order 1/s even
when n is arbitrarily large compared with s. -/

namespace GapChain.Thermal
open Filter ShortSteps
noncomputable section

theorem rank_below {B : BoxSpectrum} {s : ℕ} (hs : 0 < s) (h : RankBound B s) :
    Below B (Real.log 2 / s) := by
  intro i
  apply (pow_le_pow_iff_left₀ (B.nonneg i) (Real.exp_pos _).le hs.ne').mp
  have hp : (0:ℝ) < s := by exact_mod_cast hs
  rw [← Real.exp_nat_mul,mul_neg,mul_div_cancel₀ _ hp.ne',Real.exp_neg,
    Real.exp_log (by norm_num : (0:ℝ) < 2)]
  simpa [one_div] using rank_single h i

theorem rank_seed {T : TorusData} {s n : ℕ} (hs : 0 < s) (hn : 800 ≤ n)
    (hu : 36*s ≤ n) (h : RankBound (T.spectrum (cube (2*n))) s) :
    HasSeedRate T (Real.log 2 / s / 2) := by
  have hr : 0 < Real.log 2 / s :=
    div_pos (Real.log_pos (by norm_num)) (by exact_mod_cast hs)
  have h₀ := extend_trace (by omega : 3 ≤ 18*s) (by omega : 18*s ≤ n) (rank_below hs h)
  have he : Real.exp (-(Real.log 2 / s)*((n:ℝ)-↑(18*s:ℕ))) ≤
      Real.exp (-(Real.log 2 / s / 2)*n) := by
    rw [Real.exp_le_exp]
    have hu' : (36:ℝ)*s ≤ n := by exact_mod_cast hu
    push_cast
    linarith only [mul_le_mul_of_nonneg_left hu' hr.le]
  have hh := h₀.trans (mul_le_mul (rank_trace hs h) he (Real.exp_pos _).le (by norm_num))
  refine ⟨n,hn,?_⟩
  change 20164 * (T.spectrum (cube (2*n))).thermal n ≤ _
  linarith [Real.exp_pos (-(Real.log 2 / s / 2)*(n:ℝ))]

theorem rank_lower {T : TorusData} (hb : BddAbove (rates T)) {s n : ℕ}
    (hs : 0 < s) (hn : 800 ≤ n) (hu : 36*s ≤ n)
    (h : RankBound (T.spectrum (cube (2*n))) s) :
    Real.log 2 / 2 ≤ best T * s := by
  have hr : 0 < Real.log 2 / s / 2 := by
    have hp : 0 < Real.log 2 := Real.log_pos (by norm_num)
    positivity
  have hh := le_csSup hb (show _ ∈ rates T from Or.inr ⟨hr,rank_seed hs hn hu h⟩)
  rw [div_right_comm] at hh
  exact (div_le_iff₀ (by exact_mod_cast hs : (0:ℝ) < s)).mp hh

theorem linear_failure {T : TorusData} (hb : BddAbove (rates T))
    (hd : best T = 0) {s n : ℕ} (hs : 0 < s) (hn : 800 ≤ n) (hu : 36*s ≤ n) :
    ¬ RankBound (T.spectrum (cube (2*n))) s := by
  intro h
  have hh := rank_lower hb hs hn hu h
  rw [hd,zero_mul] at hh
  linarith [Real.log_pos (by norm_num : (1:ℝ) < 2)]

#print axioms rank_below
#print axioms rank_seed
#print axioms rank_lower
#print axioms linear_failure
end
end GapChain.Thermal
