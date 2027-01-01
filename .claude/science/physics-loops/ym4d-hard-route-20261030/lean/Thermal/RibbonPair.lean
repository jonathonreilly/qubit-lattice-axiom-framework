import Thermal.RibbonBudget

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {E : Finset (Site N)} {d : ℕ} {o : Fin (N 0)}
variable {f g : Config N → ℝ}

/-- Only links in direction 1 on E are resampled. Arbitrary dependence on
the frozen exterior is permitted on either side. -/
def ribbonReads (E : Finset (Site N)) (R : Site N → Prop) (f : Config N → ℝ) :=
  ∀ U V : Config N, (∀ e : Link N, (e.2 ≠ 1 ∨ e.1 ∉ E ∨ R e.1) → U e = V e) → f U = f V

def ribbonTest (β : ℝ) (E : Finset (Site N)) (U : Config N) (f g : Config N → ℝ)
    (z : Config N × Config N) :=
  let V := refit E U z.1
  let W := refit E U z.2
  density β V * density β W * (f V - f W) * g V

def ribbonJump (β : ℝ) (E : Finset (Site N)) (U : Config N) (o : Fin (N 0)) (i : Fin d)
    (z : Config N × Config N) :=
  β * seamRise o i.val (refit E U z.1) (refit E U z.2)

theorem ribbon_test_cont (β : ℝ) (E : Finset (Site N)) (U : Config N)
    (hf : Continuous f) (hg : Continuous g) : Continuous (ribbonTest β E U f g) := by
  have hx := refit_fibre_cont E U
  have hd := (ribbon_density_cont β).comp hx
  exact ((hd.comp continuous_fst).mul (hd.comp continuous_snd)).mul
    (((hf.comp hx).comp continuous_fst).sub ((hf.comp hx).comp continuous_snd)) |>.mul
      ((hg.comp hx).comp continuous_fst)

theorem ribbon_jump_cont (β : ℝ) (E : Finset (Site N)) (U : Config N)
    (o : Fin (N 0)) (i : Fin d) : Continuous (ribbonJump β E U o i) :=
  by
    have hc : Continuous (fun z : Config N × Config N =>
        (refit E U z.1,refit E U z.2)) :=
      ((refit_fibre_cont E U).comp continuous_fst).prodMk ((refit_fibre_cont E U).comp continuous_snd)
    unfold ribbonJump
    apply Continuous.mul continuous_const
    have hs := (seam_cont (N := N) o i.val).comp hc
    simpa only [Function.comp_def] using hs

theorem ribbon_jump_exchange (β : ℝ) (U : Config N) (o : Fin (N 0))
    (i j : Fin d) (z : Config N × Config N) :
    ribbonJump β E U o j (exchange (ribbonCut o i.val) z) =
      if j = i then -ribbonJump β E U o j z else ribbonJump β E U o j z := by
  simp only [ribbonJump,exchange]
  rw [refit_exchange _ E U z.1 z.2,refit_exchange _ E U z.2 z.1,
    seam_toggle o i.val j.val (refit_mates E U z.1 z.2)]
  simp only [Fin.val_inj]
  split <;> ring

theorem ribbon_switch_test (β : ℝ) (U : Config N)
    (hf : ribbonReads E (fun x => ribbonHeight o x = 0) f)
    (hg : ribbonReads E (fun x => d ≤ ribbonHeight o x) g)
    (i : Fin d) (z : Config N × Config N) :
    ribbonTest β E U f g (exchange (ribbonCut o i.val) z) =
      -(ribbonTest β E U f g z * Real.exp (-ribbonJump β E U o i z)) := by
  let S := ribbonCut o i.val
  have h1 (Y Z) : f (refit E U (refit S Y Z)) = f (refit E U Z) := by
    apply hf
    rintro ⟨x,j⟩ (h|h|h)
    · simp [refit,show j ≠ 1 from h]
    · simp [refit,show x ∉ E from h]
    have hx : x ∈ S := (ribbon_cut_mem ..).mpr (by change ribbonHeight o x = 0 at h; omega)
    by_cases hj : j = 1 <;> simp [refit,hx,hj]
  have h2 (Y Z) : g (refit E U (refit S Y Z)) = g (refit E U Y) := by
    apply hg
    rintro ⟨x,j⟩ (h|h|h)
    · simp [refit,show j ≠ 1 from h]
    · simp [refit,show x ∉ E from h]
    have hx : x ∉ S := mt (ribbon_cut_mem ..).mp (by change d ≤ ribbonHeight o x at h; omega)
    simp [refit,hx]
  have he : density β (refit E U (refit S z.1 z.2)) * density β (refit E U (refit S z.2 z.1)) =
      density β (refit E U z.1) * density β (refit E U z.2) *
        Real.exp (-ribbonJump β E U o i z) := by
    rw [refit_exchange S E U z.1 z.2,refit_exchange S E U z.2 z.1]
    simp only [density,← Real.exp_add,ribbonJump,← ribbon_action o i.val (refit_mates E U z.1 z.2)]
    unfold S
    congr 1
    ring
  unfold ribbonTest exchange
  dsimp only
  rw [he,h1,h1,h2]
  ring

#print axioms ribbon_test_cont
#print axioms ribbon_jump_cont
#print axioms ribbon_jump_exchange
#print axioms ribbon_switch_test
end
end GapChain.Thermal
