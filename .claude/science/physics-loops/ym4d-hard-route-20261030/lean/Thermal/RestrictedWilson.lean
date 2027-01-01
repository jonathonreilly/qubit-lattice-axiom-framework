import Thermal.MaskMoment

/-! Simultaneous restrictions on plaquette sums. The family may overlap
arbitrarily. Its total budget bounds the lost relative partition mass. -/

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {β u : ℝ}

def scorePatch (β u : ℝ) (s : Plaquettes N) (U : Config N) :=
  u^(2*s.card) * Real.exp (((1-u)*β) * totalLoss s U)

theorem scorePatch_cont (β u : ℝ) (s : Plaquettes N) : Continuous (scorePatch β u s) := by
  refine continuous_const.mul (Continuous.rexp (continuous_const.mul ?_))
  unfold totalLoss
  exact continuous_finsetSum _ fun p _ =>
    continuous_const.sub (continuous_faceTrace (p.1,⟨p.2.val,p.2.property.ne⟩))

def patchRegion (β u : ℝ) (C : Finset (Plaquettes N)) (a : Plaquettes N → ℝ) :=
  {U : Config N | ∀ s ∈ C, a s * scorePatch β u s U ≤ 1}

theorem patchRegion_measurable (β u : ℝ) (C : Finset (Plaquettes N)) (a : Plaquettes N → ℝ) :
    MeasurableSet (patchRegion β u C a) := by
  apply IsClosed.measurableSet
  rw [patchRegion,Set.ofPred_forall]
  exact isClosed_iInter fun s => by
    rw [Set.ofPred_forall]
    exact isClosed_iInter fun _ =>
      isClosed_le (continuous_const.mul (scorePatch_cont β u s)) continuous_const

def restrictedZ (β u : ℝ) (C : Finset (Plaquettes N)) (a : Plaquettes N → ℝ) :=
  ∫ U in patchRegion β u C a, density β U ∂haar N

theorem restrictedZ_le (β u : ℝ) (C : Finset (Plaquettes N)) (a : Plaquettes N → ℝ) :
    restrictedZ β u C a ≤ partition β N :=
  setIntegral_le_integral (integrable_density β N) (ae_of_all _ fun _ => (Real.exp_pos _).le)

theorem patch_mass_loss (hb : 0 < β) (hu : 0 < u) (h1 : u ≤ 1)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j)
    (C : Finset (Plaquettes N)) (a : Plaquettes N → ℝ) (ha : ∀ s ∈ C, 0 ≤ a s) :
    partition β N - restrictedZ β u C a ≤ (∑ s ∈ C, a s) * partition β N := by
  let G := patchRegion β u C a
  have hg : MeasurableSet G := patchRegion_measurable _ _ _ _
  let F (s : Plaquettes N) (U : Config N) := a s * (density β U * scorePatch β u s U)
  have hi (s) : Integrable (F s) (haar N) :=
    Continuous.integrable_of_hasCompactSupport
      (continuous_const.mul ((Continuous.rexp (continuous_const.mul (continuous_action _))).mul
        (scorePatch_cont β u s))) (HasCompactSupport.of_compactSpace _)
  have hp (s) (hs : s ∈ C) (U : Config N) : 0 ≤ F s U :=
    mul_nonneg (ha s hs) (mul_nonneg (Real.exp_pos _).le
      (mul_nonneg (pow_pos hu _).le (Real.exp_pos _).le))
  have hsum : Integrable (fun U => ∑ s ∈ C, F s U) (haar N) :=
    integrable_finsetSum _ fun s _ => hi s
  have he : partition β N - restrictedZ β u C a = ∫ U in Gᶜ, density β U ∂haar N := by
    have h := integral_add_compl hg (integrable_density β N)
    exact sub_eq_of_eq_add' h.symm
  rw [he]
  refine le_trans (setIntegral_mono_on (integrable_density β N).integrableOn
    hsum.integrableOn hg.compl ?_) ?_
  · intro U hU
    change ¬ ∀ s ∈ C, a s * scorePatch β u s U ≤ 1 at hU
    push Not at hU
    obtain ⟨s,hs,hl⟩ := hU
    refine le_trans ?_ (Finset.single_le_sum (f := fun t => F t U) (fun t ht => hp t ht U) hs)
    unfold F
    rw [mul_left_comm]
    exact le_mul_of_one_le_right (Real.exp_pos _).le hl.le
  refine le_trans (setIntegral_le_integral hsum (ae_of_all _ fun U =>
    Finset.sum_nonneg fun s hs => hp s hs U)) ?_
  rw [integral_finsetSum _ (fun s _ => hi s),Finset.sum_mul]
  refine Finset.sum_le_sum fun s hs => ?_
  simp only [F,scorePatch,mul_left_comm (density β _) (u^_),integral_const_mul]
  exact mul_le_mul_of_nonneg_left (wilson_joint_moment hb hu h1 hN s) (ha _ hs)

#print axioms scorePatch_cont
#print axioms patchRegion_measurable
#print axioms restrictedZ_le
#print axioms patch_mass_loss
end
end GapChain.Thermal
