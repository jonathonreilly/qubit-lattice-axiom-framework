import WilsonPlaneProjection

/-! Estimate a finite linear combination of boundary changes.
Only their common loss bound enters. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Junction
open Fold Wave Split Strip

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

variable {ι : Type} [Fintype ι]

include ct in
theorem sum_cost (c : ι → ℝ) (f : ι → Obs G N) :
    energyOf β (∑ i, c i • f i) ≤ (∑ i, c i ^ 2) * ∑ i, energyOf β (f i) := by
  let := probability (N:=N) G ct β
  let μ := law G N β
  let f' := ∑ i, c i • f i
  have j (i) (_ : i ∈ (univ : Finset ι)) :
      Integrable (fun U => f i U * f i U) μ := mul_int μ _ _
  have b (U : Field G N) :
      f' U * f' U ≤ (∑ i, c i ^ 2) * ∑ i, f i U * f i U := by
    simp only [f',ContinuousMap.sum_apply,ContinuousMap.smul_apply,smul_eq_mul,← sq]
    exact sum_mul_sq_le_sq_mul_sq univ c (fun i => f i U)
  have q := integral_mono (mul_int μ f' f')
    ((integrable_finsetSum univ j).const_mul _) b
  rw [integral_const_mul,integral_finsetSum univ j] at q
  exact q

def bill (c : ι → ℝ) (M : ℝ) := (∑ i, c i ^ 2) * Fintype.card ι * M^2

theorem combination (L : Slab N) (c : ι → ℝ) (f : ι → Obs G N) (v : Obs G N)
    {D M ε : ℝ} (a : ∀ i, energyOf β (remainder ct β L (f i)) ≤ M^2 * D)
    (h : ∀ U, |v U - (∑ i, c i • f i) U| ≤ ε) :
    energyOf β (remainder ct β L v) ≤ 8*ε^2 + 2*bill c M*D := by
  let g := ∑ i, c i • f i
  let R := remainder ct β L
  have e : R v = R (v-g) + R g := by rw [map_sub,sub_add_cancel]
  have j : energyOf β (R g) ≤ bill c M * D := by
    unfold g
    rw [map_sum]
    simp only [map_smul]
    refine (sum_cost ct β c (fun i => R (f i))).trans ?_
    have r := sum_le_sum (s:=univ) (fun i _ => a i)
    rw [sum_const,card_univ,nsmul_eq_mul] at r
    unfold bill
    rw [mul_assoc _ _ D,mul_assoc]
    exact mul_le_mul_of_nonneg_left r (sum_nonneg (fun i _ => sq_nonneg _))
  change energyOf β (R v) ≤ _
  rw [e]
  refine (SlabEnergy.triangle ct β _ _).trans ?_
  have w : energyOf β (R (v-g)) ≤ (2*ε)^2 := residual_le ct β L (v-g) h
  linarith only [w,j]

#print axioms sum_cost
#print axioms combination
end ObliqueWilson.Time.Information.Junction
