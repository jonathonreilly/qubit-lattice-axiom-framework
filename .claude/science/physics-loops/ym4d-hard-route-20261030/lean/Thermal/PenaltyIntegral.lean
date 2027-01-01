import Thermal.TailPenalty
import Thermal.EntropyBound

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box} {k p : PairFn (Slice R)}

def fitDivergence (k p : PairFn (Slice R)) :=
  information k p - (costMass k - costMass p)/2

def fitPenalty (k p : PairFn (Slice R)) :=
  ∫ z, tailPenalty (k z) (p z) ∂boundaryLaw R

theorem penalty_integral (hk : StrictAmp k) (hp : StrictAmp p) :
    0 ≤ fitDivergence k p ∧ fitDivergence k p ≤ fitPenalty k p ∧
      fitPenalty k p ≤ 3*fitDivergence k p := by
  have hi (a : PairFn (Slice R)) : Integrable (fun z => a z^2) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hg : Integrable (fun z => k z^2 * logDist k p z) (boundaryLaw R) :=
    ((k.continuous.pow 2).mul (continuous_dist hk hp)).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have hd : Integrable (fun z => scalarLoss (k z) (p z)) (boundaryLaw R) :=
    hg.sub (((hi k).sub (hi p)).div_const 2)
  have ht : Integrable (fun z => tailPenalty (k z) (p z)) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport
      ((continuous_const.mul ((k.continuous.sub p.continuous).pow 2)).max
        ((k.continuous.pow 2).mul ((continuous_dist hk hp).sub continuous_const)))
      (HasCompactSupport.of_compactSpace _)
  have he : fitDivergence k p = ∫ z, scalarLoss (k z) (p z) ∂boundaryLaw R := by
    unfold fitDivergence information costMass mass2
    have hb : Integrable (fun z => (k z^2-p z^2)/2) (boundaryLaw R) :=
      ((hi k).sub (hi p)).div_const 2
    rw [← integral_sub (hi k) (hi p),← integral_div]
    exact (integral_sub hg hb).symm
  rw [he,← integral_const_mul]
  exact ⟨integral_nonneg (fun z => le_trans (by positivity) (loss_floor (hk z) (hp z))),
    integral_mono hd ht (fun z => (penalty_sandwich (hk z) (hp z)).1),
    integral_mono ht (hd.const_mul _) (fun z => (penalty_sandwich (hk z) (hp z)).2)⟩

theorem log_difference (hk : StrictAmp k) (hp : StrictAmp p) :
    information k p = weighted k (ampLog k hk) - weighted k (ampLog p hp) := by
  have hi (w : PairFn (Slice R)) : Integrable (fun z => k z^2*w z) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  rw [weighted,weighted,← integral_sub (hi _) (hi _)]
  exact integral_congr_ae (ae_of_all _ fun z => mul_sub _ _ _)

#print axioms penalty_integral
#print axioms log_difference
end
end GapChain.Thermal
