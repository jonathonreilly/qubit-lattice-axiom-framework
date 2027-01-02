import Thermal.ShellRun

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V a N : ℕ} {β t : ℝ} {b : ZMod V}
  {G : ℕ → C(ChannelSpace V,ℝ)}

def shellPaid (β t : ℝ) (G : ℕ → C(ChannelSpace V,ℝ)) (i : ℕ) : ℕ :=
  if shellSize β G (i+1) ≤ Real.exp (-t)^2 * shellSize β G i then 1 else 0

def shellCount (β t : ℝ) (G : ℕ → C(ChannelSpace V,ℝ)) (N : ℕ) :=
  ∑ i ∈ Finset.range N, shellPaid β t G i

theorem shell_count (hv : 2 ≤ V) (h : ShellRun β b a G) (t : ℝ) (N : ℕ) :
    shellSize β G N ≤ Real.exp (-t*shellCount β t G N)^2 * shellSize β G 0 := by
  induction N with
  | zero => simp [shellCount]
  | succ N ih =>
    have he : shellCount β t G (N+1) = shellCount β t G N + shellPaid β t G N :=
      Finset.sum_range_succ _ N
    rw [he,Nat.cast_add,mul_add,Real.exp_add,mul_pow]
    unfold shellPaid
    split
    · rename_i hstep
      rw [Nat.cast_one,mul_one,mul_comm _ (Real.exp (-t)^2),mul_assoc]
      exact hstep.trans (mul_le_mul_of_nonneg_left ih (sq_nonneg _))
    simpa using (shell_decrease hv h (Nat.le_succ N)).trans ih

theorem shell_sparse (hv : 2 ≤ V) (ht : 0 < t)
    (hb : ¬ShellBlock β V N t) (q : ℕ) :
    ∃ (b : ZMod V) (a : ℕ) (G : ℕ → C(ChannelSpace V,ℝ)), ShellRun β b a G ∧
      Real.exp (-t*N)^2 * shellSize β G 0 < shellSize β G N ∧
      q * shellCount β (q*t) G N < N := by
  unfold ShellBlock at hb
  push Not at hb
  obtain ⟨b,a,G,h,hbad⟩ := hb
  refine ⟨b,a,G,h,hbad,?_⟩
  by_contra! hn
  apply hbad.not_ge
  refine (shell_count hv h (q*t) N).trans (mul_le_mul_of_nonneg_right
    (pow_le_pow_left₀ (Real.exp_pos _).le (Real.exp_le_exp.mpr ?_) _) (channel_pos ..))
  have he : (N:ℝ) ≤ q * (shellCount β (q*t) G N:ℝ) := by exact_mod_cast hn
  linarith only [mul_le_mul_of_nonneg_left he ht.le]

#print axioms shell_count
#print axioms shell_sparse
end
end GapChain.Thermal
