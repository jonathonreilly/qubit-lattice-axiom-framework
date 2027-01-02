import Thermal.RotateContract

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {V a N : ℕ} {β t : ℝ} {b : ZMod V}
  {G : ℕ → C(ChannelSpace V,ℝ)}

def ShellRun (β : ℝ) (b : ZMod V) (a : ℕ) (G : ℕ → C(ChannelSpace V,ℝ)) :=
  ∀ i, channelShellSpace β b (a+i) 0 (G i) ∧
    G (i+1) = channelMean (channelInside (channelRadius b) (a+i+1)) β (G i)

def shellSize (β : ℝ) (G : ℕ → C(ChannelSpace V,ℝ)) (i : ℕ) :=
  channelForm (channelLaw β V) (G i) (G i)

def ShellBlock (β : ℝ) (V N : ℕ) (t : ℝ) :=
  ∀ (b : ZMod V) (a : ℕ) (G : ℕ → C(ChannelSpace V,ℝ)), ShellRun β b a G →
    shellSize β G N ≤ Real.exp (-t*N)^2 * shellSize β G 0

theorem shell_run (hv : 2 ≤ V) {f : C(ChannelSpace V,ℝ)}
    (hf : channelReads (fun x => channelRadius b x ≤ a) f)
    (hz : (∫ z, f z ∂channelLaw β V) = 0) :
    ∃ G, ShellRun β b a G ∧ shellSize β G 0 ≤ channelForm (channelLaw β V) f f ∧
      ∀ i, ChannelRelay β b (a+i) f (G i) := by
  have : NeZero V := ⟨by omega⟩
  let D (i : ℕ) := channelInside (channelRadius b) (a+i)
  let G (i : ℕ) := Nat.rec (motive := fun _ => C(ChannelSpace V,ℝ))
    (channelMean (D 0) β f) (fun j h => channelMean (D (j+1)) β h) i
  have h (i : ℕ) : ChannelRelay β b (a+i) f (G i) := by
    induction i with
    | zero =>
      refine ⟨⟨channel_shell (channel_radius_step b) β hf,(channel_preserve _ _ _).trans hz⟩,?_⟩
      intro g hg
      exact (channel_project _ _ _ (fun z u hu =>
        hg z u fun i hi => hu i (not_lt.mpr hi)) _).symm
    | succ i ih =>
      refine ⟨⟨channel_shell (channel_radius_step b) β ?_,(channel_preserve _ (G i) _).trans ih.1.2⟩,?_⟩
      · intro z u he
        exact ih.1.1 z u fun j hj => he j (by omega)
      intro g hg
      rw [ih.2 g (fun z u he => hg z u fun j hj => he j (by omega))]
      exact (channel_project _ _ _ (fun z u hu =>
        hg z u fun j hj => hu j (not_lt.mpr hj)) _).symm
  exact ⟨G,fun i => ⟨(h i).1,rfl⟩,(channel_predictions (channel_radius_step b) hf β hv).2,h⟩

theorem shell_run_drop (h : ShellRun β b a G) (k : ℕ) :
    ShellRun β b (a+k) (fun i => G (k+i)) := by
  intro i
  simpa only [Nat.add_assoc] using h (k+i)

theorem shell_decrease (hv : 2 ≤ V) (h : ShellRun β b a G) :
    Antitone (shellSize β G) := by
  have : NeZero V := ⟨by omega⟩
  apply antitone_nat_of_succ_le
  intro i
  have hh := (h i).1.1
  let D := channelInside (channelRadius b) (a+i+1)
  have hf : channelReads D (G i) := fun z u he => hh z u fun j hj =>
    he j (by unfold D channelInside; omega)
  have hn : 0 ≤ ∫ z, channelNoise D β (G i) z ∂channelLaw β V := by
    refine integral_nonneg fun z => ?_
    have hs := channel_motion β hf z 0 (fun _ => z) (fun _ => 0) (by intro u; simp [channelForm])
    simpa using hs
  rw [channel_noise_integral hv] at hn
  unfold shellSize
  rw [(h i).2]
  exact sub_nonneg.mp hn

#print axioms shell_run
#print axioms shell_run_drop
#print axioms shell_decrease
end
end GapChain.Thermal
