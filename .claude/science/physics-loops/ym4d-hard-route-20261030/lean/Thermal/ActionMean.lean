import Thermal.LinkCoordinates
import Thermal.PairExpectation

/-! A bound on each coordinate under identical nonnegative endpoint
weights. No lower estimate on the partition function is used. -/

namespace GapChain.Thermal
open Wilson Filter
noncomputable section
variable {R : Box}

def stepSquare (f : C(Slice R, ℝ)) : PairFn (Slice R) :=
  ⟨fun z => (f z.1 - f z.2)^2,by fun_prop⟩

theorem coord_mean {β : ℝ} (hb : 0 ≤ β)
    {u : C(Slice R, ℝ)} (hu : ∀ x, 0 ≤ u x) (j : Coord R) :
    pairMean β u (stepSquare (linkCoord β j) * temporal β R) ≤ form β u u := by
  let t : Coord R → C(Slice R, ℝ) := linkCoord β
  let c := Real.exp (-β * Fintype.card (Edge R))
  let M := pairMean β u
  let k := temporal β R
  let A := stepSquare (t j) * k
  have hc : 0 < c := Real.exp_pos _
  have hh (h : ℝ) (hh : 0 < h) : Real.exp (-(h^2/2)) * M A ≤ M k := by
    have hp : 0 ≤ M (shiftKernel h t j) := mean_gram β u (shiftKernel_gram h t j)
    have he : M ((h^2 * Real.exp (-(h^2/2))) • A) ≤ M (h^2 • k - c • shiftKernel h t j) := by
      refine mean_mono β hu fun x y => ?_
      simp only [A,k,ContinuousMap.smul_apply,ContinuousMap.sub_apply,
        ContinuousMap.mul_apply,smul_eq_mul,stepSquare,ContinuousMap.coe_mk,temporal_coords hb]
      unfold t c
      linarith only [mul_le_mul_of_nonneg_left (shiftKernel_bound h (linkCoord β) j x y) hc.le]
    rw [map_sub,map_smul,map_smul,map_smul,smul_eq_mul,smul_eq_mul,smul_eq_mul] at he
    apply le_of_mul_le_mul_left _ (pow_pos hh 2)
    linarith only [he,mul_nonneg hc.le hp]
  rw [← mean_temporal]
  have he : Continuous (fun h : ℝ => Real.exp (-(h^2/2)) * M A) := by fun_prop
  have hf := le_of_tendsto (he.continuousWithinAt (x := 0) (s := Set.Ioi 0))
    (show ∀ᶠ h : ℝ in nhdsWithin 0 (Set.Ioi 0), Real.exp (-(h^2/2)) * M A ≤ M k from
      Filter.mem_of_superset self_mem_nhdsWithin (fun h => hh h))
  simpa only [zero_pow (by decide : 2 ≠ 0),zero_div,neg_zero,Real.exp_zero,one_mul] using hf

def measuredCost (β : ℝ) (R : Box) : PairFn (Slice R) :=
  ∑ j : Coord R, stepSquare (linkCoord β j) * temporal β R

theorem measuredCost_apply {β : ℝ} (hb : 0 ≤ β) (x y : Slice R) :
    measuredCost β R (x,y) = 2 * β * temporalAction (x,y) * temporal β R (x,y) := by
  simp only [measuredCost,ContinuousMap.sum_apply,ContinuousMap.mul_apply,stepSquare,
    ContinuousMap.coe_mk,← Finset.sum_mul,link_variation hb]

theorem action_mean {β : ℝ} (hb : 0 ≤ β)
    {u : C(Slice R, ℝ)} (hu : ∀ x, 0 ≤ u x) :
    pairMean β u (measuredCost β R) ≤ 8 * Fintype.card (Edge R) * form β u u := by
  unfold measuredCost
  rw [map_sum]
  refine (Finset.sum_le_sum (s := Finset.univ) fun j _ => coord_mean hb hu j).trans_eq ?_
  rw [Finset.sum_const,Finset.card_univ,coord_count,nsmul_eq_mul,Nat.cast_mul]
  norm_num

#print axioms coord_mean
#print axioms measuredCost_apply
#print axioms action_mean
end
end GapChain.Thermal
