import Thermal.PatchSlice
import Thermal.TrimSquare
import Thermal.ResponseBound

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {R : Box} {β u : ℝ} {t : ℕ}

/-- A one-sided observable with integral at most the partition function. -/
def patchScore (s : SlicePatch R) (β u : ℝ) : C(Slice R,ℝ) :=
  ContinuousMap.const _ (u^(2*s.edges.card)) * sliceTilt s ((1-u)*β)

theorem score_cost (s : SlicePatch R) (hb : 0 < β) (hu : 0 < u) (h1 : u ≤ 1)
    (hv : R.Valid) (t : ℕ) :
    weighted (cylinder β R t) (firstWeight (patchScore s β u)) ≤ Z β (2*(t+1)) R := by
  have h : firstWeight (patchScore s β u) =
      ContinuousMap.const _ (u^(2*s.edges.card)) * firstWeight (sliceTilt s ((1-u)*β)) := rfl
  rw [h,weight_factor]
  have ha := mul_le_mul_of_nonneg_left (slice_moment s hb hu h1 hv t)
    (pow_pos hu (2*s.edges.card)).le
  rw [mul_inv_cancel_left₀ (pow_pos hu _).ne'] at ha
  exact ha

def patchPair (s l : SlicePatch R) (β u : ℝ) : PairFn (Slice R) :=
  firstWeight (patchScore s β u) + lastWeight (patchScore l β u)

theorem patchPair_cost (s l : SlicePatch R) (hb : 0 < β) (hu : 0 < u) (h1 : u ≤ 1)
    (hv : R.Valid) (t : ℕ) :
    weighted (cylinder β R t) (patchPair s l β u) ≤ 2 * Z β (2*(t+1)) R := by
  rw [patchPair,weighted_add,weighted_sides,two_mul]
  exact add_le_add (score_cost s hb hu h1 hv t) (score_cost l hb hu h1 hv t)

theorem patchPair_nonneg (s l : SlicePatch R) (β u : ℝ) (hu : 0 < u) (z) :
    0 ≤ patchPair s l β u z := by
  simp only [patchPair,firstWeight,lastWeight,patchScore,sliceTilt,ContinuousMap.coe_mk,
    ContinuousMap.add_apply,ContinuousMap.mul_apply,ContinuousMap.const_apply]
  positivity

theorem trim_mass {k p w : PairFn (Slice R)} (hp : StrictAmp p)
    (hle : ∀ z, p z ≤ k z) (hw : ∀ z, 0 ≤ w z) {B : ℝ}
    (he : ∀ z, w z ≤ B → p z = k z) :
    B * (costMass k - costMass p) ≤ weighted k w := by
  have hi (q : PairFn (Slice R)) : Integrable (fun z => q z^2) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  unfold costMass mass2 weighted
  rw [← integral_sub (hi k) (hi p),← integral_const_mul]
  have hj : Integrable (fun z => B * (k z^2-p z^2)) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  refine integral_mono hj (Continuous.integrable_of_hasCompactSupport (by fun_prop)
    (HasCompactSupport.of_compactSpace _)) fun z => ?_
  by_cases hz : w z ≤ B
  · rw [he z hz,sub_self,mul_zero]
    exact mul_nonneg (sq_nonneg _) (hw z)
  rw [mul_comm (k z^2)]
  exact mul_le_mul (le_of_not_ge hz) (sub_le_self _ (sq_nonneg _))
    (sub_nonneg.mpr (pow_le_pow_left₀ (hp z).le (hle z) 2)) (hw z)

#print axioms score_cost
#print axioms patchPair_cost
#print axioms patchPair_nonneg
#print axioms trim_mass
end
end GapChain.Thermal
