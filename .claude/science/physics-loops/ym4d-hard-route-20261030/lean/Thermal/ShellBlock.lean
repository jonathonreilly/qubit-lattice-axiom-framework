import Thermal.ShellRun

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V a N : ℕ} {β t : ℝ} {b : ZMod V}
  {G : ℕ → C(ChannelSpace V,ℝ)}

theorem shell_repeat (hv : 2 ≤ V) (ht : 0 < t) (hn : 0 < N)
    (hb : ShellBlock β V N t) (h : ShellRun β b a G) (n : ℕ) :
    shellSize β G n ≤ Real.exp (t*N-t*n)^2 * shellSize β G 0 := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    by_cases he : n ≤ N
    · refine (shell_decrease hv h (Nat.zero_le n)).trans ?_
      have hl : 1 ≤ Real.exp (t*N-t*n) := Real.one_le_exp_iff.mpr
        (sub_nonneg.mpr (mul_le_mul_of_nonneg_left (by exact_mod_cast he) ht.le))
      exact le_mul_of_one_le_left (channel_pos ..) (one_le_pow₀ hl)
    have hu := hb _ _ _ (shell_run_drop h (n-N))
    change shellSize β G (n-N+N) ≤ Real.exp (-t*N)^2 * shellSize β G (n-N+0) at hu
    rw [Nat.sub_add_cancel (by omega),Nat.add_zero] at hu
    refine hu.trans ((mul_le_mul_of_nonneg_left (ih (n-N) (by omega)) (sq_nonneg _)).trans_eq ?_)
    rw [← mul_assoc,← mul_pow,← Real.exp_add,Nat.cast_sub (by omega)]
    ring_nf

theorem shell_cov (hv : 2 ≤ V) (ht : 0 < t) (hn : 0 < N) (hb : ShellBlock β V N t)
    {n : ℕ} {K M : ℝ} {f g : C(ChannelSpace V,ℝ)}
    (hf : channelReads (fun x => channelRadius b x ≤ a) f)
    (hg : channelReads (fun x => a+(n+2) ≤ channelRadius b x) g)
    (hf' : ∀ z, ‖f z‖ ≤ K) (hg' : ∀ z, ‖g z‖ ≤ M) :
    let μ := channelLaw β V
    |(∫ z, f z * g z ∂μ) - (∫ z, f z ∂μ) * ∫ z, g z ∂μ| ≤
      K*M * Real.exp (t*N) * Real.exp (-t*n) := by
  let μ := channelLaw β V
  have : IsProbabilityMeasure μ := jointState_probability _ _ _ _ hv
  have hK : 0 ≤ K := (norm_nonneg _).trans (hf' 1)
  have hM : 0 ≤ M := (norm_nonneg _).trans (hg' 1)
  obtain ⟨hz,he,hu⟩ := channel_centered μ f g
  let F := channelCenter μ f
  have hs : channelReads (fun x => channelRadius b x ≤ a) F := by
    intro z y hy
    simp only [F,channelCenter,ContinuousMap.sub_apply,ContinuousMap.smul_apply,
      ContinuousMap.one_apply,hf _ _ hy]
  obtain ⟨G,hr,h₀,hw⟩ := shell_run hv hs hz
  have ha := (hw n).2 g (fun z u hu => hg z u fun i hi => hu i (by omega))
  have hq := (shell_repeat hv ht hn hb hr n).trans (mul_le_mul_of_nonneg_left
    (h₀.trans (hu.trans (channel_square_bound μ f hf'))) (sq_nonneg _))
  have hh := (channel_schwarz μ (G n) g).trans
    (mul_le_mul hq (channel_square_bound μ g hg') (channel_pos ..) (by positivity))
  dsimp only
  rw [← he,ha,mul_assoc _ (Real.exp _),← Real.exp_add,neg_mul,← sub_eq_add_neg]
  apply (sq_le_sq₀ (abs_nonneg _) (by positivity)).mp
  rw [sq_abs]
  exact hh.trans_eq (by ring)

#print axioms shell_repeat
#print axioms shell_cov
end
end GapChain.Thermal
