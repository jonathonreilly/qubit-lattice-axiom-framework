import Thermal.PenaltyIntegral
import Thermal.PairFit

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box} {k p : PairFn (Slice R)} {f e : Edge R}

def fitAmp (h : PairFn (Slice R)) : PairFn (Slice R) :=
  ⟨fun z => Real.exp (h z),by fun_prop⟩

theorem fit_pos (h : PairFn (Slice R)) : StrictAmp (fitAmp h) := fun _ => Real.exp_pos _

theorem pair_projection (hk : StrictAmp k) (hp : StrictAmp p)
    (ha : Allowed f e (ampLog p hp)) :
    fitDivergence k p = pairCost f e k + fitDivergence (recoupled f e k hk) p := by
  have hr := recoupled_pos f e hk
  have hm : costMass k = costMass (recoupled f e k hk) := by
    rw [← hidden_mass e k,← hidden_mass e (recoupled f e k hk),recoupled_end]
  have hw {w : PairFn (Slice R)} (h : Allowed f e w) :
      weighted k w = weighted (recoupled f e k hk) w := by
    obtain ⟨a,b,h₁,h₂,rfl⟩ := h
    exact weighted_match f e hk h₁ h₂
  rw [fitDivergence,fitDivergence,pair_exact f e hk,hm,log_difference hk hp,
    log_difference hk hr,log_difference hr hp,hw ha,hw (allowed_recoupled hk f e)]
  ring

theorem pair_penalty (hk : StrictAmp k) {h : PairFn (Slice R)} (ha : Allowed f e h) :
    pairCost f e k ≤ fitPenalty k (fitAmp h) := by
  have he : ampLog _ (fit_pos h) = h := by
    ext z
    exact Real.log_exp _
  have hu := (penalty_integral hk (fit_pos h)).2.1
  rw [pair_projection hk (fit_pos h) (he.symm ▸ ha : Allowed f e (ampLog _ (fit_pos h)))] at hu
  exact le_trans (le_add_of_nonneg_right (penalty_integral (recoupled_pos f e hk) (fit_pos h)).1) hu

theorem product_penalty (hk : StrictAmp k) (f e : Edge R) :
    fitPenalty k (fitAmp (ampLog _ (recoupled_pos f e hk))) ≤ 3*pairCost f e k := by
  have he : fitAmp (ampLog _ (recoupled_pos f e hk)) = recoupled f e k hk := by
    ext z
    exact Real.exp_log (recoupled_pos f e hk z)
  have hm : costMass k = costMass (recoupled f e k hk) := by
    rw [← hidden_mass e k,← hidden_mass e (recoupled f e k hk),recoupled_end]
  rw [he,pair_exact f e hk]
  have hu := (penalty_integral hk (recoupled_pos f e hk)).2.2
  rwa [fitDivergence,hm,sub_self,zero_div,sub_zero] at hu

#print axioms fit_pos
#print axioms pair_projection
#print axioms pair_penalty
#print axioms product_penalty
end
end GapChain.Thermal
