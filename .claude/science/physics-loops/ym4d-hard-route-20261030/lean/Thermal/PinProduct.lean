import Thermal.PinInformation

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Kernel Wilson.Periodic
variable {R : Box} {β : ℝ} {n t : ℕ}
variable {k : PairFn (Slice R)}
variable {ι : Type} [Fintype ι] {f g : ι → C(Slice R,ℝ)}

theorem pin_last_weight (k : PairFn (Slice R)) (g : C(Slice R,ℝ)) :
    weighted k (lastWeight g) = ∫ y, marginal k y ^ 2 * g y ∂sliceHaar R := by
  rw [weighted,integral_prod_symm _ (ribbon_int (by fun_prop))]
  simp only [lastWeight,ContinuousMap.coe_mk,integral_mul_const,marginal_square]

theorem pin_weight_product (β : ℝ) (t : ℕ) (f g : C(Slice R,ℝ)) :
    let a := marginal (cylinder β R t)
    weighted (cylinder β R t) (firstWeight f) * weighted (cylinder β R t) (lastWeight g) =
      ∫ z, (a z.1 ^ 2 * a z.2 ^ 2) * (f z.1 * g z.2) ∂boundaryLaw R := by
  rw [← weighted_sides β t f,pin_last_weight,pin_last_weight,← integral_prod_mul]
  exact integral_congr_ae (ae_of_all _ fun _ => by ring)

theorem pin_mass_bound (β : ℝ) (t : ℕ) (δ : ℝ)
    (ht : ∀ x y, ∑ i, f i x * g i y ≤ Real.exp (2*δ) *
      pinLikelihood (cylinder β R t) (cylinder_strict β R t) (x,y)) :
    (∑ i, weighted (cylinder β R t) (firstWeight (f i)) *
      weighted (cylinder β R t) (lastWeight (g i))) ≤ Real.exp (2*δ) * costMass (cylinder β R t)^2 := by
  let k := cylinder β R t
  let p (z : Slice R × Slice R) := marginal k z.1 ^ 2 * marginal k z.2 ^ 2
  let T (i : ι) (z : Slice R × Slice R) := p z * (f i z.1 * g i z.2)
  have hi (i) : Integrable (T i) (boundaryLaw R) := ribbon_int (by unfold T p; fun_prop)
  have hs : Integrable (fun z => ∑ i, T i z) (boundaryLaw R) :=
    integrable_finsetSum _ (fun i _ => hi i)
  have hu : Integrable (fun z => Real.exp (2*δ) * (costMass k * k z ^ 2)) (boundaryLaw R) :=
    ribbon_int (by fun_prop)
  have hh : (∫ z, ∑ i, T i z ∂boundaryLaw R) ≤
      ∫ z, Real.exp (2*δ) * (costMass k * k z ^ 2) ∂boundaryLaw R := by
    refine integral_mono hs hu fun z => ?_
    simp only [T,← Finset.mul_sum]
    have hp : 0 ≤ p z := mul_nonneg (sq_nonneg _) (sq_nonneg _)
    refine (mul_le_mul_of_nonneg_left (ht z.1 z.2) hp).trans_eq ?_
    rw [mul_left_comm]
    exact congrArg (Real.exp (2*δ) * ·) (pin_likelihood_mass (cylinder_strict β R t) z)
  rw [integral_finsetSum _ (fun i _ => hi i),integral_const_mul,integral_const_mul] at hh
  simp only [pin_weight_product,sq (costMass _)]
  exact hh

#print axioms pin_last_weight
#print axioms pin_weight_product
#print axioms pin_mass_bound
end
end GapChain.Thermal
