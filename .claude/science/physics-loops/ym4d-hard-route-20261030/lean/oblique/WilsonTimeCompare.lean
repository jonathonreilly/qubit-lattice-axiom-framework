import WilsonTimeTest

/-!
Use Haar and Wilson projections onto the same set of coordinates.
Only the proof of convergence at a fixed cutoff uses a density ratio.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time
open Fold Wave

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

def energyOf (β : ℝ) (f : Obs G N) := ∫ U, f U * f U ∂law G N β

theorem split_norm [IsProbabilityMeasure (law G N β)] (f g : Obs G N) (e : test (law G N β) g f = energyOf β g) :
    energyOf β (f-g) = energyOf β f - energyOf β g := by
  let μ := law G N β
  change test μ g f = test μ g g at e
  change test μ (f-g) (f-g) = test μ f f - test μ g g
  rw [map_sub,symmetry μ (f-g) f,symmetry μ (f-g) g,map_sub,map_sub,symmetry μ f g,e]
  ring

include ct in
theorem baseline (f : Obs G N) :
    energyOf 0 f = ∫ U, f U * f U ∂base G N := by
  change (∫ U, f U * f U ∂law G N 0) = _
  rw [law_int ct]
  simp [weight]

include ct in
theorem comparable (N : ℕ) [NeZero N] :
    ∃ d : ℝ, 0 < d ∧ d ≤ 1 ∧ ∀ f g : Obs G N, energyOf 0 f ≤ energyOf 0 g →
      d * energyOf β f ≤ energyOf β g := by
  let w := weight (G := G) (N := N) β
  let ν := base G N
  have c : Continuous w := weight_cont ct β
  obtain ⟨x,_,hx⟩ := isCompact_univ.exists_isMinOn Set.univ_nonempty c.continuousOn
  obtain ⟨y,_,hy⟩ := isCompact_univ.exists_isMaxOn Set.univ_nonempty c.continuousOn
  have a : 0 < w x := Real.exp_pos _
  have b : 0 < w y := Real.exp_pos _
  have i (f : Obs G N) : Integrable (fun U => w U * (f U * f U)) ν :=
    (c.mul (f.continuous.mul f.continuous)).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  refine ⟨w x / w y,div_pos a b,(div_le_one b).mpr (hx (Set.mem_univ y)),?_⟩
  intro f g h
  rw [baseline ct,baseline ct] at h
  have top := integral_mono (i f) ((mul_int ν f f).const_mul (w y))
    (fun U => mul_le_mul_of_nonneg_right (hy (Set.mem_univ U)) (mul_self_nonneg _))
  have bot := integral_mono ((mul_int ν g g).const_mul (w x)) (i g)
    (fun U => mul_le_mul_of_nonneg_right (hx (Set.mem_univ U)) (mul_self_nonneg _))
  rw [integral_const_mul] at top bot
  change w x / w y * (∫ U, f U * f U ∂law G N β) ≤ ∫ U, g U * g U ∂law G N β
  rw [law_int ct,law_int ct,← mul_div_assoc]
  apply div_le_div_of_nonneg_right _ (integral_nonneg fun _ => (Real.exp_pos _).le)
  refine (mul_le_mul_of_nonneg_left top (div_pos a b).le).trans ?_
  rw [← mul_assoc,div_mul_cancel₀ _ b.ne']
  exact (mul_le_mul_of_nonneg_left h a.le).trans bot

variable [IsProbabilityMeasure (law G N β)]

theorem loss (d : Depth N) (K : ℕ → Bool) (f : Obs G N) :
    energyOf β (f-project d K ct β f) = energyOf β f - energyOf β (project d K ct β f) :=
  split_norm β _ _ (project_test d K ct β f _ (project_kept d K ct β f)).symm

theorem optimal (d : Depth N) (K : ℕ → Bool) (f g : Obs G N) (kg : Kept d K g) :
    energyOf β (f-project d K ct β f) ≤ energyOf β (f-g) := by
  let v := project d K ct β f
  let μ := law G N β
  have e : test μ (v-g) (f-g) = energyOf β (v-g) := by
    have k : Kept d K (v-g) := by
      intro U V
      simp only [ContinuousMap.sub_apply,v,project_kept d K ct β f U V,kg U V]
    change test μ (v-g) (f-g) = test μ (v-g) (v-g)
    rw [map_sub,map_sub,show test μ (v-g) v = _ from project_test d K ct β f _ k]
  have p : 0 ≤ energyOf β (v-g) := (square μ).pos (v-g)
  rw [show f - project d K ct β f = (f-g)-(v-g) by unfold v; abel,split_norm β _ _ e]
  exact sub_le_self _ p

#print axioms split_norm
#print axioms baseline
#print axioms comparable
#print axioms loss
#print axioms optimal
end ObliqueWilson.Time
